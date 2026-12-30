# Projection lens, 13 elements, 16.03 mm, f/2.29

- lens: US7619833B2/table-15
- source: US7619833B2
- example: Table 15 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.03
- f_number: 2.29
- half_field_deg: 32.85
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
16.03 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.471 | 3.17 | 1.6968 / 55.46 | element 1 |
| 2 | 203.309 | 0.2 | air |  |
| 3 | 37.994 | 1.2 | 1.80518 / 25.46 | element 2 |
| 4 | 11.654 | 5.28 | air |  |
| 5 | -420.334 | 1.2 | 1.62041 / 60.34 | element 3 |
| 6 | 19.939 | 9.07 | air |  |
| 7 | 86.923 | 1.2 | 1.8061 / 33.27 | element 4 |
| 8 | 31.779 | 2.01 | air |  |
| 9 | 119.688 | 4.5 | 1.80518 / 25.46 | element 5 |
| 10 | -26.561 | 6.09 | air |  |
| 11 | -19.081 | 4.7 | 1.5168 / 64.2 | element 6 |
| 12 | -16.622 | 19.02 | air |  |
| 13 | 80.583 | 4.5 | 1.5168 / 64.2 | element 7 |
| 14 | -22.326 | 1.6 | air |  |
| 15 | -19.155 | 1.2 | 1.8042 / 46.5 | element 8 |
| 16 | 20.348 | 6.3 | 1.5168 / 64.2 | element 9 |
| 17 | -33.804 | 3.24 | air |  |
| 18 | 46.138 | 6.27 | 1.497 / 81.61 | element 10 |
| 19 | -24.018 | 0.37 | air |  |
| 20 | 43.383 | 1.2 | 1.834 / 37.34 | element 11 |
| 21 | 15.496 | 6.77 | 1.5168 / 64.2 | element 12 |
| 22 | 356.731 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.62 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6193562 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.03 | mm | 0.0641 | printed | Table 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
