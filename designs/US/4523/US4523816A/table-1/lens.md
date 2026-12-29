# Mirror telephoto lens for 24 x 36 mm, set to a close object

- lens: US4523816A/table-1
- source: US4523816A
- example: Table I, in text.md
- type: telescope, mirrors and lenses
- elements: 9
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 281.6
- magnification: -0.125
- wavelength_um: 0.5876
- reading: AI

## Description

A mirror telephoto lens for small-picture cameras, by Vivitar. Two spherical mirrors are followed by
seven small lenses in two groups. The rear group moves to focus, so the large mirrors can stay
fixed. The table has the position for close objects, about 3 m away.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3189.048 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 6 (focal length divided by entrance pupil diameter).
- Field: image heights up to 21.63.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -235.42 | -60.83 | mirror | primary mirror, patent surface M1 |
| 2 | sphere | -163.995 | 59.66 | mirror | secondary mirror, patent surface M2 |
| 3 | sphere | 180.151 | 7.6 | 1.517 / 64.2 | patent surface S1 |
| 4 | sphere | -35.596 | 2.54 | 1.648 / 33.8 | patent surface S2 |
| 5 | sphere | -70.64 | 15.54 | air | patent surface S3 |
| 6 | sphere | 113.479 | 5 | 1.847 / 23.8 | patent surface S4 |
| 7 | sphere | -143.114 | 0.1 | air | patent surface S5 |
| 8 | sphere | -786.272 | 2.43 | 1.834 / 37.3 | patent surface S6 |
| 9 | sphere | 30.664 | 3.87 | 1.501 / 58.6 | patent surface S7 |
| 10 | sphere | 79.859 | 19.322 | air | patent surface S8 |
| 11 | sphere | -33.498 | 2.12 | 1.487 / 55.4 | patent surface S9 |
| 12 | sphere | 199.25 | 3 | 1.648 / 33.8 | patent surface S10 |
| 13 | sphere | -325.4 | 57.68725 | air | patent surface S11 |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length at the close position |  | 281.6 | mm | 1.13 | printed | below Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths 437.1 to 281.6 but only one set of distances. It gives 281.45,
  so it is the close position. The magnification there is printed as about -0.125.
- The distance S3 to S4 for a far object is not printed. With about 0.5 mm the focal length is 437
  and the image stays at the same place, so this fits.
- Field: half of the diagonal of the 24 x 36 mm picture.
- Two flat elements (a seal and a filter) behind the lens are drawn but not in the table.
- F-number: printed for the lens as 1/6.0, probably for a far object.
- Tables II to IV are not in LensAtlas: their focal lengths come out as 250, 121 and 173 mm instead
  of the printed 261, 264 and 437, and the power of the rear group in II and IV does not agree with
  Table V. The misprints could not be found, also not in the page images.
- The table was read by an AI from the text of the patent and traced before it was taken.
