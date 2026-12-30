# Endoscope relay lens that adds pincushion distortion, NA 0.07, table 2

- lens: US5625488A/table-2
- source: US5625488A
- example: Table 2, FIG. 2, in text.md
- type: microscope relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.982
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

- Object at a distance of 7.63 from surface 1.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Numerical aperture at the object 0.07.
- Field: object heights up to 2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -660 | 4.8 | 1.7923/47.2 |  |
| 2 | -7.12 | 1.62 | 1.5848/40.6 |  |
| 3 | infinity | 33.05 | air |  |
| 4 | 33.2 | 4.87 | 1.6864/44.2 |  |
| 5 | -7.12 | 3.25 | 1.7462/28.0 |  |
| 6 | -24.52 | 30.18 | air |  |
| 7 | 21.25 | 1.62 | 1.7923/47.2 |  |
| 8 | 5.54 | 5.6 | 1.5821/53.4 |  |
| 9 | -21.25 | 7.31 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.982 |  | 0.004 | printed | text |
| image | distance from the last surface to the paraxial image |  | 7.31 |  | 0.06 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths have no unit: they are for an object to image distance of 100.
- The text gives the distortion as about 2.4 % at a field diameter of 4.
- Stop: not marked. In a relay lens telecentric on both sides it lies in the middle lens.
- The printed distances add up to 99.93, and the paraxial image lies 7.35 behind the last surface
  instead of the printed 7.31.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. All 5 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.5821 is the glass with 1.57957 at the d
  line.
