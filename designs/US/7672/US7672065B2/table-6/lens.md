# Projection lens, 14 elements, 15.97 mm, f/2.29

- lens: US7672065B2/table-6
- source: US7672065B2
- example: Table 6 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.97
- f_number: 2.29
- half_field_deg: 32.945
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.97 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.945 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.232 | 1.2 | 1.834 / 37.34 | element 1 |
| 2 | 15.426 | 4.38 | air |  |
| 3 | 97.82 | 2.96 | 1.80518 / 25.46 | element 2 |
| 4 | -54.07 | 0.2 | air |  |
| 5 | 229.321 | 1.24 | 1.7725 / 49.62 | element 3 |
| 6 | 13.45 | 5.24 | air |  |
| 7 | -24.982 | 2.46 | 1.80518 / 25.46 | element 4 |
| 8 | 17.389 | 8.5 | 1.72342 / 37.99 | element 5 |
| 9 | -32.334 | 0.2 | air |  |
| 10 | 140.172 | 4.23 | 1.80518 / 25.46 | element 6 |
| 11 | -39.457 | 2.9 | air |  |
| 12 | -21.673 | 3.46 | 1.48749 / 70.45 | element 7 |
| 13 | -18.133 | 25.41 | air |  |
| 14 | -52.526 | 7.96 | 1.48749 / 70.45 | element 8 |
| 15 | -15.651 | 2.59 | 1.8042 / 46.5 | element 9 |
| 16 | 25.512 | 6.15 | 1.62374 / 47.05 | element 10 |
| 17 | -28.648 | 0.2 | air |  |
| 18 | 34.154 | 5.96 | 1.48749 / 70.45 | element 11 |
| 19 | -32.542 | 0.2 | air |  |
| 20 | 41.205 | 1.2 | 1.834 / 37.34 | element 12 |
| 21 | 15.797 | 7.17 | 1.48749 / 70.45 | element 13 |
| 22 | -320.015 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6247508 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.97 | mm | 0.0639 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
