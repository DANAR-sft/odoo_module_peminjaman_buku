from odoo import models, fields

class PeminjamanBuku(models.Model):
    _name = "peminjaman.buku"
    _description = "Peminjaman Buku"

    borrower_name = fields.Char(string='Nama Peminjam', required=True)
    book_title = fields.Char(string='Judul Buku', required=True)
    borrow_date = fields.Date(string='Tanggal Pinjam')
    return_date = fields.Date(string='Tanggal Kembali')
    state = fields.Selection([
        ('borrowed', 'Dipinjam'),
        ('returned', 'Dikembalikan')
    ], string='Status', default='borrowed')