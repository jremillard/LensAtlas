# Projection lens, 14 elements, 15.98 mm, f/2.29

- lens: US7672065B2/table-3
- source: US7672065B2
- example: Table 3 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.98
- f_number: 2.29
- half_field_deg: 32.625
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.98 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.625 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.325 | 1.2 | 1.834 / 37.34 | element 1 |
| 2 | 15.076 | 5.5 | air |  |
| 3 | -169.279 | 2.47 | 1.80518 / 25.46 | element 2 |
| 4 | -38.056 | 0.2 | air |  |
| 5 | 231394.363 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 15.501 | 4.83 | air |  |
| 7 | -33.059 | 1.4 | 1.80518 / 25.46 | element 4 |
| 8 | 18.494 | 7.75 | 1.7495 / 35.04 | element 5 |
| 9 | -32.396 | 0.6 | air |  |
| 10 | 185.517 | 3.87 | 1.80518 / 25.46 | element 6 |
| 11 | -43.625 | 2.88 | air |  |
| 12 | -22.063 | 3.63 | 1.48749 / 70.45 | element 7 |
| 13 | -17.956 | 26.98 | air |  |
| 14 | -49.144 | 4 | 1.5168 / 64.2 | element 8 |
| 15 | -18.736 | 1.83 | air |  |
| 16 | -15.306 | 1 | 1.8061 / 40.73 | element 9 |
| 17 | 21.679 | 6.29 | 1.60342 / 38 | element 10 |
| 18 | -27.234 | 0.2 | air |  |
| 19 | 43.767 | 6.57 | 1.497 / 81.61 | element 11 |
| 20 | -22.619 | 0.2 | air |  |
| 21 | 40.18 | 1.2 | 1.834 / 37.34 | element 12 |
| 22 | 15.932 | 7.47 | 1.48749 / 70.45 | element 13 |
| 23 | -137.785 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6276995 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.98 | mm | 0.0639 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
