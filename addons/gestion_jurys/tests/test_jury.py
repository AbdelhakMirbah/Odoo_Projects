from odoo.tests.common import TransactionCase

class TestJury(TransactionCase):

    def setUp(self):
        super(TestJury, self).setUp()
        # Initialisation : On récupère le modèle gestion.jury
        self.jury_model = self.env['gestion.jury']

    def test_create_jury_defaults(self):
        """Test la création d'un jury et vérification des valeurs par défaut."""
        # Création d'un enregistrement simple
        jury = self.jury_model.create({
            'name': 'Soutenance Test PFA',
            'salle': 'B12'
        })
        
        # Vérifications
        self.assertEqual(jury.president, "MIRBAH Abdelhak", 
            "Erreur: Le président par défaut devrait être MIRBAH Abdelhak")
        self.assertEqual(jury.decision, 'valide', 
            "Erreur: La décision par défaut devrait être 'valide'")

    def test_update_jury_decision(self):
        """Test de la mise à jour de la note et de la décision."""
        jury = self.jury_model.create({
            'name': 'Soutenance Rattrapage',
            'salle': 'A1'
        })
        
        # Modification de l'enregistrement
        jury.write({
            'decision': 'ajourne',
            'note': 8.0,
            'membres': 'Prof. A, Prof. B'
        })
        
        # Vérification des changements
        self.assertEqual(jury.decision, 'ajourne', "La décision devrait être passée à 'ajourne'")
        self.assertEqual(jury.note, 8.0, "La note devrait être de 8.0")
        self.assertIn('Prof. A', jury.membres, "La liste des membres devrait contenir Prof. A")
