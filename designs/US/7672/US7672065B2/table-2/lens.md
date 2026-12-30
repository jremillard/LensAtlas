# Projection lens, 14 elements, 15.95 mm, f/2.29

- lens: US7672065B2/table-2
- source: US7672065B2
- example: Table 2 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.95
- f_number: 2.29
- half_field_deg: 32.98
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.95 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.98 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.623 | 1.2 | 1.834 / 37.34 | element 1 |
| 2 | 15.13 | 4.79 | air |  |
| 3 | 169.84 | 2.77 | 1.80518 / 25.46 | element 2 |
| 4 | -50.405 | 0.2 | air |  |
| 5 | -3436.423 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 14.444 | 5.13 | air |  |
| 7 | -27.012 | 1.4 | 1.80518 / 25.46 | element 4 |
| 8 | 17.852 | 7.98 | 1.7495 / 35.04 | element 5 |
| 9 | -31.098 | 1.06 | air |  |
| 10 | 268.532 | 3.94 | 1.80518 / 25.46 | element 6 |
| 11 | -39.794 | 3.03 | air |  |
| 12 | -21.097 | 3.41 | 1.497 / 81.61 | element 7 |
| 13 | -17.958 | 28.17 | air |  |
| 14 | -92.353 | 4.59 | 1.5168 / 64.2 | element 8 |
| 15 | -21.593 | 2.54 | air |  |
| 16 | -16.555 | 1.01 | 1.8061 / 40.73 | element 9 |
| 17 | 22.631 | 6.1 | 1.60342 / 38 | element 10 |
| 18 | -29.459 | 0.2 | air |  |
| 19 | 43.811 | 6.41 | 1.497 / 81.61 | element 11 |
| 20 | -23.607 | 0.21 | air |  |
| 21 | 42.444 | 1.2 | 1.834 / 37.34 | element 12 |
| 22 | 16.494 | 7.29 | 1.48749 / 70.45 | element 13 |
| 23 | -145.343 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6239591 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.95 | mm | 0.0638 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
