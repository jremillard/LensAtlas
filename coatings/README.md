# Coatings

What common coatings do to light: how much they reflect and let through, by wavelength, angle and
polarization, with the phase. This is for simulating lenses, mirrors, splitters and filters. This is a first set of ten.

| coating | kind | reflects or lets through (straight on, unless noted) | compared with | matches |
|---|---|---|---|---|
| [magnesium fluoride](papers/2023/10.3390_mi15010064/mgf2-single-layer/coating.md) | anti-reflection, 1 layer | reflects 1.5% on ordinary glass, 0.2% on dense glass | 3 printed values | 3 of 3 |
| [conventional, 7 layers](US/9726/US9726869B2/table-6-glass-1.52/coating.md) | anti-reflection | reflects 0.1 to 0.4%, at 60 degrees 3 to 6% | curves at 0, 30, 45, 60 degrees | 32 of 34 |
| [porous top, 5 layers](US/9726/US9726869B2/table-5-glass-1.52/coating.md) | anti-reflection | reflects under 0.2%, at 60 degrees 2 to 4% | curves at 0, 45, 60 degrees | 36 of 38 |
| [porous top, 7 layers](US/9726/US9726869B2/table-4-glass-1.62/coating.md) | anti-reflection, denser glass | reflects under 0.2% | curve | 8 of 9 |
| [aluminum](calculated/aluminum/bare/coating.md) | metal mirror | reflects 90 to 92%, at 60 degrees 88 to 91% | material data only | none printed |
| [protected silver](papers/2022/10.3390_nano12071054/silver-130nm/coating.md) | metal mirror | reflects 98% and more | 2 round numbers | 2 of 2 |
| [cold mirror, 28 layers](US/10133/US10133068B2/table-1-invention/coating.md) | dielectric mirror | reflects 95% at 30 degrees, lets infrared through | curves of reflection and phase | 18 of 19 |
| [splitter cube, 60 layers](US/8817/US8817371B1/table-2-pbs1/coating.md) | polarizing beam splitter | lets through 98.7% of p and 0.24% of s | 2 printed averages | 2 of 2 |
| [27 layers](US/6538/US6538824B1/ir-cut-27-layers/coating.md) | infrared-cut filter | cuts off at about 667 nm | curve, 2 printed limits | 12 of 13 |
| [40 layers](US/8693/US8693089B2/table-1/coating.md) | infrared-cut filter | cuts off at 678 nm | 6 printed values | 6 of 6 |

Each coating is a `coating.json` with a [strict schema](schema/coating-1.schema.json) and a table
`response.csv`, so that any program can read them. [FORMAT.md](FORMAT.md) describes the files,
[coatings.csv](coatings.csv) is the list for programs,
[examined.csv](examined.csv) lists what was looked at and why it was left out,
[checked.csv](checked.csv) the second check of every file.

All values are calculated from the layers. The printed values they were compared with
are design values too, not measurements of coatings that were made.

## Does the coating matter?

Test lens: the [Nikon zoom of US 9,726,869](../designs/US/9726/US9726869B2/example-1/lens.md), 20
elements with 28 surfaces between glass and air, wide setting, center of the image, 420 to 680 nm.

| on every glass-air surface | light that gets through | double reflections, relative to the image light |
|---|---|---|
| bare glass | 12% | 81% |
| fixed 1.5% | 61% | 8.8% |
| magnesium fluoride | 62% | 7.8% |
| fixed 0.5% | 83% | 1.6% |
| conventional, 7 layers | 71% | 4.6% |
| porous top, 7 layers, recipe nearest to each glass | 83% | 1.2% |

The last column counts all light that is reflected twice, whether or not it reaches the sensor.
A separate ray tracer that follows this light finds that what lands on the sensor falls from 32% of the image light with bare glass to 2.1% with magnesium fluoride.
The 7-layer coating is designed for glass of 1.52 and does worse on this lens's denser glasses.

What this shows:

- **Coated or not matters a great deal.** A lens with many elements can't be simulated as bare glass.
- **For brightness, one number per surface is enough.** A fixed 1.5% gives the same as magnesium fluoride.
- **The curve matters for ghosts and color, and the layers matter for angle.** The conventional coating
  reflects ten times more at 60 degrees than straight on.
- **Mirrors, splitters and filters need the full table.** One number can't describe them.
- **Most makers don't say what is on their lens.** So a few typical coatings serve better than hundreds of recipes.

## Can a made-up stack replace the real one?

Suppose only the curve straight on is known. A stack of ordinary materials was fitted to it, and its prediction
for 45 degrees compared with the real coating. Typical error, in percentage points of reflection, for s and p light:

| coating | error at 45 degrees |
|---|---|
| magnesium fluoride, protected silver | 0.02 or less |
| anti-reflection with a porous top layer | 1.4 and 0.3, no better than using the straight-on curve |
| dielectric mirror, 15 layers | 20 to 29 |
| infrared-cut filter, 27 layers | 11 to 21 |

So for coatings of many layers the real layers are needed. A curve alone is not enough.

## How far to trust the numbers

- With a printed index, the calculation follows a printed curve to about 0.01 to 0.1 percentage points.
- Without one, the result can be several points off, because films differ from maker to maker.
- The change of index with color has to come from other measurements. Leaving it out makes the
  anti-reflection curve of the 5-layer coating about five times worse.
- Real coatings vary from piece to piece. That is not in these files.
