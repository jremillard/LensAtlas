# Projection lens, 14 elements, 15.93 mm, f/2.29

- lens: US7486450B2/table-3
- source: US7486450B2
- example: Table 3 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 32.975
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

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
| 1 | 70.489 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | -260.316 | 1.15 | air |  |
| 3 | 36.942 | 1.2 | 1.80518 / 25.46 | element 2 |
| 4 | 12.782 | 3.82 | air |  |
| 5 | 154.147 | 1.2 | 1.80518 / 25.46 | element 3 |
| 6 | 18.891 | 3.62 | air |  |
| 7 | -32.477 | 1.73 | 1.8042 / 46.5 | element 4 |
| 8 | 32.49 | 5 | 1.74077 / 27.76 | element 5 |
| 9 | -18.951 | 1.42 | air |  |
| 10 | -13.373 | 1.4 | 1.71736 / 29.5 | element 6 |
| 11 | -22.882 | 0.1 | air |  |
| 12 | -48.045 | 5.7 | 1.71736 / 29.5 | element 7 |
| 13 | -19.558 | 30.47 | air |  |
| 14 | 232.465 | 4.89 | 1.51742 / 52.16 | element 8 |
| 15 | -27.481 | 1.39 | air |  |
| 16 | 118.905 | 6 | 1.48749 / 70.45 | element 9 |
| 17 | -18.003 | 5 | 1.8042 / 46.5 | element 10 |
| 18 | 54.195 | 2.95 | air |  |
| 19 | 39.606 | 6.2 | 1.48749 / 70.45 | element 11 |
| 20 | -27.838 | 0.2 | air |  |
| 21 | 34.934 | 1.4 | 1.8061 / 33.27 | element 12 |
| 22 | 15.755 | 6.3 | 1.48749 / 70.45 | element 13 |
| 23 | -323.311 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.6 | element 14 |
| 25 | -44 | 0.66 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6434877 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
