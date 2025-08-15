import csv
from io import BytesIO
from django.http import HttpResponse
import xlsxwriter
from reportlab.pdfgen import canvas

# CSV
def generate_csv_report(attendances):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="attendance.csv"'

    writer = csv.writer(response)
    writer.writerow(['Employee', 'Date', 'Check In', 'Check Out'])
    for att in attendances:
        writer.writerow([att.employee.name, att.date, att.check_in_time, att.check_out_time])
    return response

# XLSX
def generate_xlsx_report(attendances):
    output = BytesIO()
    workbook = xlsxwriter.Workbook(output)
    worksheet = workbook.add_worksheet()
    worksheet.write_row(0, 0, ['Employee', 'Date', 'Check In', 'Check Out'])

    row = 1
    for att in attendances:
        worksheet.write_row(row, 0, [att.employee.name, str(att.date), str(att.check_in_time), str(att.check_out_time)])
        row += 1

    workbook.close()
    output.seek(0)
    response = HttpResponse(output.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="attendance.xlsx"'
    return response

# PDF
def generate_pdf_report(attendances):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="attendance.pdf"'

    p = canvas.Canvas(response)
    y = 800
    p.drawString(100, y, "Attendance Report")
    y -= 40
    p.drawString(50, y, "Employee")
    p.drawString(200, y, "Date")
    p.drawString(300, y, "Check In")
    p.drawString(400, y, "Check Out")
    y -= 20

    for att in attendances:
        p.drawString(50, y, att.employee.name)
        p.drawString(200, y, str(att.date))
        p.drawString(300, y, str(att.check_in_time))
        p.drawString(400, y, str(att.check_out_time))
        y -= 20
        if y < 50:
            p.showPage()
            y = 800

    p.showPage()
    p.save()
    return response
