"""An original inspired-by perfume a beginner can mix at home.

Bright Sicilian citrus over a rose-jasmine heart with a lychee
sparkle, drying down to patchouli, vetiver, vanilla and soft musk —
the public note structure of Coco Mademoiselle, rebuilt from
ordinary essential oils and a kitchen scale. Not the commercial
formula; a home blend in the same spirit.
"""

RECIPE = """\
Citrus-Rose Musk, inspired by Coco Mademoiselle (makes ~30 ml)

You need: a small glass bottle with spray top, a kitchen scale or
pipettes, perfumer's alcohol (or 190-proof Everclear), distilled
water, and the essential oils / fragrance oils below. Work in a
ventilated room, away from flames — alcohol is flammable.

Concentrate (about 4.5 ml total, roughly 90 drops):
  Top:    sweet orange oil 24 drops, bergamot oil (FCF, bergapten-
          free) 18 drops
  Heart:  rose absolute or rose fragrance oil 14 drops, jasmine
          absolute or jasmine fragrance oil 10 drops, lychee
          fragrance oil 6 drops
  Base:   patchouli oil 6 drops, vetiver oil 4 drops, vanilla
          extract (or vanillin solution) 8 drops, white musk
          fragrance oil 10 drops

Steps:
1. Add the base oils to the bottle first, then the heart, then the
   citrus top. Swirl gently after each layer.
2. Top up with 24 ml perfumer's alcohol. Cap and shake for 10
   seconds.
3. Rest it in a dark cupboard for 2 weeks, shaking once a day.
   This maceration is where the sharp edges melt together; one
   week works, two is noticeably smoother.
4. Add 1.5 ml distilled water, shake, rest 2 more days. If it
   turns cloudy, let it sit a day and decant the clear part.
5. Label with the date. Spray on pulse points; expect 4-6 hours.

Safety: this is about a 15% fragrance load — keep any single oil
under ~3% of the finished bottle, use FCF bergamot (regular
bergamot is phototoxic in sunlight), and patch-test on the inner
elbow for 24 hours before wearing. Skip it on broken skin, keep
away from eyes, and stop if it itches. Not for children or pets.
"""


def main() -> None:
    # Every public note and the safety beats must survive edits.
    for note in ("orange", "bergamot", "rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "musk"):
        assert note in RECIPE.lower(), f"missing note: {note}"
    assert "patch-test" in RECIPE and "maceration" in RECIPE
    print(RECIPE)


if __name__ == "__main__":
    main()
