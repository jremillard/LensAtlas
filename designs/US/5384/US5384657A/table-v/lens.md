# Laser beam expander with a liquid lens, 10 times

- lens: US5384657A/table-v
- source: US5384657A
- example: Table V, in text.md
- type: laser beam expander
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Makes a laser beam wider. A liquid between two glasses corrects the color so well that it needs no
focusing from violet to the near infrared, 0.4 to 0.8 um. By Lockheed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.8902 | 3 | 1.805182 / 25.432 | SF6 |
| 2 | -13.3843 | 189.8179 | air |  |
| 3 | -855.2442 | 3 | 1.620901 / 60.308 | SK51 |
| 4 | -67.53 | 0.5 | 1.640346 / 13.534 | liquid Cargille 642134 |
| 5 | -62.8071 | 3 | 1.805182 / 25.432 | SF6 |
| 6 | -99.5378 | 10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_expansion | width of the beam behind the lens divided by the width in front |  | 10 |  | 0.02 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle lens of the cemented group is a liquid, Cargille 642134, held between two glass lenses.
- The patent gives the index of the three materials at five wavelengths. The glasses are Schott SF6
  and SK51. The liquid has 1.640346 at 587.56 nm, 1.675371 at 486.13, 1.628057 at 656.27, 1.712492
  at 435.84 and 1.621531 at 706.52 nm.
- The narrow beam enters at surface 1. Aperture and field are not printed as numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
