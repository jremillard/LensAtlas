# Endoscope relay lens that adds pincushion distortion, NA 0.09, table 4

- lens: US5625488A/table-4
- source: US5625488A
- example: Table 4, FIG. 4, in text.md
- type: microscope relay lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.97
- numerical_aperture: 0.09
- object_field_mm: 5.0
- wavelength_um: 0.5461
- reading: AI

## Description

A lens that hands a picture on through a tube, as in an endoscope, by ETB Endoskopische Technik. It
is telecentric on both sides. Its two field lenses are not symmetrical: together they bend the
picture outwards at the edge (pincushion distortion), and that cancels the barrel distortion of the
objective in front. All lengths are scaled so that object and image are 100 apart.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is at the e line too.

## System

- Object at a distance of 4.3 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: object heights up to 2.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.8 | 0.98 | 1.5343/48.5 |  |
| 2 | 8.02 | 3.91 | 1.7206/47.7 |  |
| 3 | -42.6 | 25.44 | air |  |
| 4 | 34.06 | 3.91 | 1.6734/46.8 |  |
| 5 | -34.06 | 0.85 | air |  |
| 6 | 9.065 | 2.56 | 1.6734/46.8 |  |
| 7 | infinity | 3.48 | 1.7343/28.2 |  |
| 8 | 5.855 | 2.18 | air |  |
| 9 | -5.855 | 3.48 | 1.7343/28.2 |  |
| 10 | infinity | 2.56 | 1.6734/46.8 |  |
| 11 | -9.065 | 3.91 | air |  |
| 12 | 34.06 | 3.91 | 1.6743/46.8 |  |
| 13 | -34.06 | 28.98 | air |  |
| 14 | 12.32 | 1.17 | 1.7480/44.4 |  |
| 15 | 5.11 | 3.71 | 1.5421/59.4 |  |
| 16 | -146 | 4.67 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.97 |  | 0.004 | printed | text |
| image | distance from the last surface to the paraxial image |  | 4.67 |  | 0.06 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths have no unit: they are for an object to image distance of 100.
- The text gives the distortion as about 3.2 % at a field diameter of 5.
- Stop: not marked. In a relay lens telecentric on both sides it lies in the middle lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. 6 of the 7 glasses are in the glass catalogs
  with this index at the e line (546.1 nm), none at the d line: 1.5343 is the glass with 1.53172 at
  the d line.
