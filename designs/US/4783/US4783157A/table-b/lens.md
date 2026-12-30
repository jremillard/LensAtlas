# Symmetrical wide copier lens with even light, f/10, ten elements, table B

- lens: US4783157A/table-b
- source: US4783157A
- example: Table B, in text.md
- type: copier lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 10
- half_field_deg: 40.2
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Xerox for a photocopier that lights and copies the whole page at once. The two halves are
mirror images of each other. Strong bent lenses at both ends let more light through at the edge of
the picture, so the corners of the copy get less dark than with usual wide lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 257.417 from surface 1.
- Stop: surface 10.
- F-number 10 (focal length divided by entrance pupil diameter).
- Half field: 40.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.436112 | 6.582286 | 1.67270 / 32.17 |  |
| 2 | 80.307693 | 0.1 | air |  |
| 3 | 68.98133 | 2.4 | 1.60311 / 60.69 |  |
| 4 | 35.845191 | 38.233828 | air |  |
| 5 | 62.091592 | 6.975 | 1.83400 / 37.34 |  |
| 6 | 128.83068 | 0.803556 | air |  |
| 7 | 447.534231 | 3.035434 | 1.67270 / 32.17 |  |
| 8 | 50.443979 | 14.696875 | 1.60729 / 59.47 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | infinity | 14.696875 | 1.60729 / 59.47 |  |
| 12 | -50.443979 | 3.035434 | 1.67270 / 32.17 |  |
| 13 | -447.534231 | 0.803556 | air |  |
| 14 | -128.83068 | 6.975 | 1.83400 / 37.34 |  |
| 15 | -62.091592 | 38.233828 | air |  |
| 16 | -35.845191 | 2.4 | 1.60311 / 60.69 |  |
| 17 | -68.98133 | 0.1 | air |  |
| 18 | -80.307693 | 6.582286 | 1.67270 / 32.17 |  |
| 19 | -67.436112 | 257.4178 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text below table C |
| total | distance from object to image | magnification -1 | 660.3 | mm | 2.7 | printed | text below table C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated for the printed magnification of 1. The distance from object to image
  is then 662.5 mm; the patent prints 660.3 mm for all three lenses (0.3 % less, perhaps at another
  color).
- Stop: the text says that the stop is in the middle, between the two flat faces. It is its own row
  here, so the numbers of the surfaces behind it are one higher than in the patent.
- Field: the text prints a half angle of 40.2 degrees for table A and says that the lens is for
  whole documents. The object height is calculated from it.
- Printed range of the magnification: 0.64 to 1.55.
- The table was read by an AI from the text of the patent and traced before it was taken.
