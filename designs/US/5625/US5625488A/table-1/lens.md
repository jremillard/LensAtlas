# Endoscope relay lens that adds pincushion distortion, NA 0.07, table 1

- lens: US5625488A/table-1
- source: US5625488A
- example: Table 1, FIG. 1, in text.md
- type: microscope relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.986
- numerical_aperture: 0.07
- object_field_mm: 4.0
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

- Object at a distance of 7.84 from surface 1.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Numerical aperture at the object 0.07.
- Field: object heights up to 2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.25 | 1.5848/40.6 |  |
| 2 | 8.11 | 4.59 | 1.7923/47.2 |  |
| 3 | infinity | 31.06 | air |  |
| 4 | 21.76 | 4.54 | 1.6557/44.6 |  |
| 5 | -7.86 | 3 | 1.7343/28.2 |  |
| 6 | -34.36 | 33.88 | air |  |
| 7 | 14.7 | 3.84 | 1.5749/57.3 |  |
| 8 | -8.11 | 2 | 1.7923/47.2 |  |
| 9 | -47.7 | 8 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.986 |  | 0.004 | printed | text |
| image | distance from the last surface to the paraxial image |  | 8 |  | 0.06 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths have no unit: they are for an object to image distance of 100.
- The text gives the distortion as about 1.8 % at a field diameter of 4.
- Stop: not marked. In a relay lens telecentric on both sides it lies in the middle lens.
- The patent calls surfaces 1 to 9 r_11 to r_19.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. All 5 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.5749 is the glass with 1.57250 at the d
  line.
