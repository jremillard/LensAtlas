# Relay lens corrected at five wavelengths

- lens: US4768869A/table-3
- source: US4768869A
- example: Table III, FIG. 1A
- type: microscope relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 45.5
- magnification: -10.667
- wavelength_um: 0.54607
- reading: AI

## Description

From the patent "Catadioptric imaging system" by Lockheed. The four lenses that enlarge the first
image of the telescope, used as a lens of its own. Only calcium fluoride and the glass Hoya LAC7 are
used. The patent says that this pair brings light of five colors in the visible and near infrared to
one focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at a distance of 35.9 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.0667.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.576 | 3.1122 | 1.65426/58.15 | patent surface 15 |
| 2 | 24.8794 | 9.1637 | air | patent surface 16 |
| 3 | 20.5751 | 3.89025 | 1.43500/95.06 | patent surface 17 |
| 4 | -51.76535 | 0.9646 | air | patent surface 18 |
| 5 | 88.1062 | 3.1122 | 1.65426/58.15 | patent surface 19 |
| 6 | 13.8957 | 1.1466 | air | patent surface 20 |
| 7 | 15.77485 | 3.89025 | 1.43500/95.06 | patent surface 21 |
| 8 | -55.3371 | 512.3044 | air | patent surface 22 |

Materials are index / Abbe number. 1.435 is calcium fluoride and 1.65426 is Hoya LAC7.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.5 | mm | 0.91 | printed | Table III |
| magnification | magnification |  | -10.667 |  | 0.3 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints all lengths as multiples of the focal length. They are multiplied by 45.5 mm
  here, so that the lenses have the same size as in Table I with a focal length of 100 m, the size
  of the plots.
- Rounding: many lengths are printed with only two or three digits, so the focal length follows from
  them only roughly.
- The table was read by an AI from the text of the patent and traced before it was taken.
