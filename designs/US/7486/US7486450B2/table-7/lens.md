# Projection lens, 15 elements, 15.93 mm, f/2.29

- lens: US7486450B2/table-7
- source: US7486450B2
- example: Table 7 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 32.98
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 15 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.98 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.931 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | -4318.776 | 1.15 | air |  |
| 3 | 26.555 | 1.2 | 1.80518 / 25.46 | element 2 |
| 4 | 12.082 | 3.97 | air |  |
| 5 | 79.183 | 1.2 | 1.80518 / 25.46 | element 3 |
| 6 | 16.478 | 3.45 | air |  |
| 7 | -52.074 | 1.8 | 1.8042 / 46.5 | element 4 |
| 8 | 32.306 | 5 | 1.71736 / 29.5 | element 5 |
| 9 | -18.472 | 0.95 | air |  |
| 10 | -14.276 | 2.6 | 1.5168 / 64.2 | element 6 |
| 11 | 104.858 | 1.6 | air |  |
| 12 | 91.621 | 5 | 1.58144 / 40.89 | element 7 |
| 13 | -19.414 | 0.2 | air |  |
| 14 | -25.821 | 3.5 | 1.5168 / 64.2 | element 8 |
| 15 | -31.898 | 26.11 | air |  |
| 16 | 316.605 | 5 | 1.5168 / 64.2 | element 9 |
| 17 | -31.354 | 1.95 | air |  |
| 18 | 74.983 | 6 | 1.5168 / 64.2 | element 10 |
| 19 | -19.202 | 5 | 1.8042 / 46.5 | element 11 |
| 20 | 51.662 | 1.83 | air |  |
| 21 | 39.494 | 6 | 1.5168 / 64.2 | element 12 |
| 22 | -29.476 | 0.2 | air |  |
| 23 | 42.479 | 1.4 | 1.8061 / 33.27 | element 13 |
| 24 | 16.297 | 6.1 | 1.5168 / 64.2 | element 14 |
| 25 | -323.311 | 34 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 27 | -44 | 0.66 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | 0.6506972 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
