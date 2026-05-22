from django.shortcuts import render, redirect, get_object_or_404
from .models import Invoice
from .forms import InvoiceForm, InvoiceItemFormSet
from django.template.loader import render_to_string
from django.http import HttpResponse
import pdfkit


def invoice_list(request):
    invoices = Invoice.objects.all().order_by('-id')
    return render(request, 'invoice_list.html', {'invoices': invoices})


def create_invoice(request):
    form = InvoiceForm(request.POST or None)
    formset = InvoiceItemFormSet(request.POST or None)

    if form.is_valid() and formset.is_valid():
        invoice = form.save()
        items = formset.save(commit=False)

        for item in items:
            item.invoice = invoice
            item.save()

        return redirect('invoice_list')

    return render(request, 'invoice_form.html', {
        'form': form,
        'formset': formset
    })


def update_invoice(request, id):
    invoice = get_object_or_404(Invoice, id=id)
    form = InvoiceForm(request.POST or None, instance=invoice)
    formset = InvoiceItemFormSet(request.POST or None, instance=invoice)

    if form.is_valid() and formset.is_valid():
        form.save()
        formset.save()
        return redirect('invoice_list')

    return render(request, 'invoice_form.html', {
        'form': form,
        'formset': formset
    })


def delete_invoice(request, id):
    invoice = get_object_or_404(Invoice, id=id)
    invoice.delete()
    return redirect('invoice_list')


def invoice_detail(request, id):
    invoice = get_object_or_404(Invoice, id=id)
    return render(request, 'invoice_detail.html', {'invoice': invoice})


def download_invoice(request, id):
    invoice = get_object_or_404(Invoice, id=id)

    html = render_to_string('invoice_pdf.html', {'invoice': invoice})

    config = pdfkit.configuration(
        wkhtmltopdf=r'C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe'
    )

    pdf = pdfkit.from_string(html, False, configuration=config)

    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="invoice.pdf"'

    return response
