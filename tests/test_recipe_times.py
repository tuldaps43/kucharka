import unittest

from recipe_logic import Recipe, RecipeTime, recipe_to_tex


class RecipeTimeTests(unittest.TestCase):
    def test_explicit_total_time_is_preserved(self):
        recipe = Recipe(
            nazev="Vánočka",
            cas="4 hodiny",
            casy=[RecipeTime(popis="Příprava", hodnota="40 minut")],
        )

        tex = recipe_to_tex(recipe)

        self.assertEqual(recipe.cas, "4 hodiny")
        self.assertIn(r"\recept{Vánočka}{4 hodiny}", tex)

    def test_missing_total_time_falls_back_to_first_nonempty_time(self):
        recipe = Recipe(casy=[RecipeTime(popis="Prázdný"), RecipeTime(hodnota="40 minut")])

        recipe.normalize()

        self.assertEqual(recipe.cas, "40 minut")


if __name__ == "__main__":
    unittest.main()