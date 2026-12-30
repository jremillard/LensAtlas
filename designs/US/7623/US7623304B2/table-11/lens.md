# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-11
- source: US7623304B2
- example: Table 11 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 33.005
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.636 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 13.94 | 5.45 | air |  |
| 3 | 169.366 | 3.53 | 1.72342 / 37.99 | element 2 |
| 4 | -49.798 | 0.2 | air |  |
| 5 | 182.654 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 15.566 | 3.36 | air |  |
| 7 | -103.632 | 1.2 | 1.834 / 37.35 | element 4 |
| 8 | 42.89 | 5.84 | air |  |
| 9 | 944.127 | 3.82 | 1.744 / 44.9 | element 5 |
| 10 | -35.362 | 3.24 | air |  |
| 11 | -16.204 | 3.47 | 1.48749 / 70.45 | element 6 |
| 12 | -14.941 | 0.2 | air |  |
| 13 | 61.576 | 3.3 | 1.84666 / 23.78 | element 7 |
| 14 | -226.495 | 24.07 | air |  |
| 15 | -53.054 | 1.2 | 1.834 / 37.35 | element 8 |
| 16 | 21.605 | 4.89 | 1.48749 / 70.45 | element 9 |
| 17 | -32.029 | 8.49 | air |  |
| 18 | 42.51 | 5.56 | 1.5168 / 64.2 | element 10 |
| 19 | -31.794 | 0.2 | air |  |
| 20 | 44.583 | 1.2 | 1.801 / 34.97 | element 11 |
| 21 | 16.572 | 6.93 | 1.48749 / 70.45 | element 12 |
| 22 | -127.515 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6391576 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
