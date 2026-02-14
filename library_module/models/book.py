from odoo import models, fields

class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Book"

    name = fields.Char(string="Title")          # ← likely you called it 'name', not 'title'
    author_id = fields.Many2one('library.author', string="Author")
    description = fields.Text(string="Description")
