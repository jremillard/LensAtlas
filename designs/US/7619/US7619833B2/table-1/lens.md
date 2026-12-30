# Projection lens, 15 elements, 16 mm, f/2.29

- lens: US7619833B2/table-1
- source: US7619833B2
- example: Table 1 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16
- f_number: 2.29
- half_field_deg: 32.88
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 15 elements with spherical surfaces only. The focal length is 16
mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.88 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.078 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | 1000.129 | 1.2 | air |  |
| 3 | 32.331 | 1.31 | 1.80518 / 25.46 | element 2 |
| 4 | 11.85 | 4.7 | air |  |
| 5 | 143.706 | 1.21 | 1.7725 / 49.62 | element 3 |
| 6 | 20.097 | 3.51 | air |  |
| 7 | -37.689 | 1.8 | 1.8042 / 46.5 | element 4 |
| 8 | 42.348 | 6.72 | 1.62004 / 36.3 | element 5 |
| 9 | -21.792 | 1.04 | air |  |
| 10 | 262.058 | 5 | 1.80518 / 25.46 | element 6 |
| 11 | -72.385 | 3.88 | air |  |
| 12 | -18.963 | 2.94 | 1.713 / 53.94 | element 7 |
| 13 | -17.333 | 26.11 | air |  |
| 14 | -68.618 | 5 | 1.5168 / 64.2 | element 8 |
| 15 | -26.651 | 0.2 | air |  |
| 16 | 1006.199 | 3.45 | 1.5168 / 64.2 | element 9 |
| 17 | -53.317 | 2.41 | air |  |
| 18 | -21.474 | 1.03 | 1.8042 / 46.5 | element 10 |
| 19 | 37.794 | 4.67 | 1.5168 / 64.2 | element 11 |
| 20 | -45.08 | 0.2 | air |  |
| 21 | 62.112 | 6 | 1.713 / 53.94 | element 12 |
| 22 | -32.937 | 0.2 | air |  |
| 23 | 59.382 | 1.2 | 1.8061 / 33.27 | element 13 |
| 24 | 17.519 | 7.45 | 1.48749 / 70.45 | element 14 |
| 25 | -89.381 | 34 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 27 | -44 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | 0.6310482 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16: the patent prints the radius -1006.2. With that the focal length would be 16.19 mm.
  With 1006.2 it is the printed 16.00 mm and the image falls in the same place as in the sister
  tables, so the minus sign is a misprint.
- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
