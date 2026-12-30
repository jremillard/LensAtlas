# Projection lens, 15 elements, 16 mm, f/2.29

- lens: US7486450B2/table-1
- source: US7486450B2
- example: Table 1 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16
- f_number: 2.29
- half_field_deg: 32.865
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
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.865 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.25 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 1.16 | air |  |
| 3 | 27.311 | 1.2 | 1.80518 / 25.46 | element 2 |
| 4 | 12.138 | 4.07 | air |  |
| 5 | 92.547 | 1.2 | 1.8061 / 40.73 | element 3 |
| 6 | 17.045 | 3.74 | air |  |
| 7 | -36.388 | 1.2 | 1.8042 / 46.5 | element 4 |
| 8 | 30.503 | 4.98 | 1.6727 / 32.17 | element 5 |
| 9 | -18.82 | 2.58 | air |  |
| 10 | -13.913 | 2.25 | 1.72916 / 54.67 | element 6 |
| 11 | -23.849 | 0.2 | air |  |
| 12 | -52.994 | 5 | 1.80518 / 25.46 | element 7 |
| 13 | -33.94 | 0.34 | air |  |
| 14 | -54.078 | 3.38 | 1.48749 / 70.45 | element 8 |
| 15 | -21.051 | 27.52 | air |  |
| 16 | -103.355 | 3.04 | 1.697 / 48.51 | element 9 |
| 17 | -29.361 | 1.29 | air |  |
| 18 | 65.511 | 4.96 | 1.497 / 81.61 | element 10 |
| 19 | -20.364 | 4.41 | 1.8042 / 46.5 | element 11 |
| 20 | 55.62 | 5.13 | air |  |
| 21 | 42.848 | 6 | 1.5168 / 64.2 | element 12 |
| 22 | -33.313 | 0.2 | air |  |
| 23 | 40.041 | 1.4 | 1.801 / 34.97 | element 13 |
| 24 | 16.566 | 6 | 1.48749 / 70.45 | element 14 |
| 25 | -323.311 | 34 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 27 | -44 | 0.66 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | 0.6505584 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
