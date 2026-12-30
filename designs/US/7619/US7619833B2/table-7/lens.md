# Projection lens, 14 elements, 15.94 mm, f/2.29

- lens: US7619833B2/table-7
- source: US7619833B2
- example: Table 7 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.94
- f_number: 2.29
- half_field_deg: 32.975
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.94 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.975 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.697 | 3.31 | 1.62041 / 60.34 | element 1 |
| 2 | 537.648 | 0.2 | air |  |
| 3 | 33.21 | 1.2 | 1.8042 / 46.5 | element 2 |
| 4 | 10.897 | 5.09 | air |  |
| 5 | 96.825 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 22.572 | 4.12 | air |  |
| 7 | -43.615 | 1.7 | 1.8061 / 33.27 | element 4 |
| 8 | 13.83 | 8.2 | 1.757 / 47.71 | element 5 |
| 9 | -59.539 | 0.99 | air |  |
| 10 | 139.654 | 4.08 | 1.80518 / 25.46 | element 6 |
| 11 | -33.608 | 4.08 | air |  |
| 12 | -18.909 | 3.16 | 1.5168 / 64.2 | element 7 |
| 13 | -17.065 | 22.05 | air |  |
| 14 | -66.49 | 2.57 | 1.5168 / 64.2 | element 8 |
| 15 | -22.519 | 2.28 | air |  |
| 16 | -16.191 | 1 | 1.8042 / 46.5 | element 9 |
| 17 | 23.233 | 5.96 | 1.56883 / 56.04 | element 10 |
| 18 | -24.767 | 1.44 | air |  |
| 19 | 50.144 | 6.39 | 1.48749 / 70.45 | element 11 |
| 20 | -22.444 | 0.2 | air |  |
| 21 | 41.598 | 1.2 | 1.8061 / 33.27 | element 12 |
| 22 | 15.968 | 7.12 | 1.56883 / 56.04 | element 13 |
| 23 | 694.277 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6270431 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.94 | mm | 0.0638 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
