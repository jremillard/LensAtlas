# Symmetrical wide copier lens with even light, f/10, ten elements, table C

- lens: US4783157A/table-c
- source: US4783157A
- example: Table C, in text.md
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

- Object at a distance of 269.24 from surface 1.
- Stop: surface 10.
- F-number 10 (focal length divided by entrance pupil diameter).
- Half field: 40.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.640958 | 6.582286 | 1.67270 / 32.17 |  |
| 2 | 111.178381 | 0.1 | air |  |
| 3 | 60.075936 | 2.4 | 1.60311 / 60.69 |  |
| 4 | 31.913736 | 25.960165 | air |  |
| 5 | 47.799041 | 6.975 | 1.83400 / 37.34 |  |
| 6 | 78.903395 | 1.248697 | air |  |
| 7 | 239.375238 | 3.035434 | 1.67270 / 32.17 |  |
| 8 | 44.508344 | 14.696875 | 1.60729 / 59.47 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | infinity | 14.696875 | 1.60729 / 59.47 |  |
| 12 | -44.508344 | 3.035434 | 1.67270 / 32.17 |  |
| 13 | -239.375238 | 1.248697 | air |  |
| 14 | -78.903395 | 6.975 | 1.83400 / 37.34 |  |
| 15 | -47.799041 | 25.960165 | air |  |
| 16 | -31.913736 | 2.4 | 1.60311 / 60.69 |  |
| 17 | -60.075936 | 0.1 | air |  |
| 18 | -111.178381 | 6.582286 | 1.67270 / 32.17 |  |
| 19 | -89.640958 | 269.2401 | air |  |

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
