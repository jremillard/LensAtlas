# Projection lens, 15 elements, 15.93 mm, f/2.29

- lens: US7486450B2/table-8
- source: US7486450B2
- example: Table 8 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 32.99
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
- Half field: 32.99 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.957 | 3.04 | 1.5168 / 64.2 | element 1 |
| 2 | -988.89 | 1.14 | air |  |
| 3 | 34.363 | 1.2 | 1.80518 / 25.46 | element 2 |
| 4 | 11.831 | 4.01 | air |  |
| 5 | 79.541 | 1.2 | 1.80518 / 25.46 | element 3 |
| 6 | 17.857 | 3.53 | air |  |
| 7 | -41.517 | 1.6 | 1.8042 / 46.5 | element 4 |
| 8 | 40.347 | 5 | 1.71736 / 29.5 | element 5 |
| 9 | -17.256 | 0.97 | air |  |
| 10 | -13.865 | 1.4 | 1.5168 / 64.2 | element 6 |
| 11 | 92.438 | 0.1 | air |  |
| 12 | 60.711 | 5.1 | 1.58144 / 40.89 | element 7 |
| 13 | -20.652 | 2 | air |  |
| 14 | -19.416 | 3.5 | 1.5168 / 64.2 | element 8 |
| 15 | -18.591 | 25.98 | air |  |
| 16 | -2007.69 | 5 | 1.5168 / 64.2 | element 9 |
| 17 | -33.991 | 2.4 | air |  |
| 18 | 57.339 | 6 | 1.5168 / 64.2 | element 10 |
| 19 | -19.047 | 5 | 1.8042 / 46.5 | element 11 |
| 20 | 45.56 | 2.2 | air |  |
| 21 | 41.552 | 6 | 1.5168 / 64.2 | element 12 |
| 22 | -26.131 | 0.2 | air |  |
| 23 | 41.611 | 1.41 | 1.8061 / 33.27 | element 13 |
| 24 | 16.337 | 6.1 | 1.5168 / 64.2 | element 14 |
| 25 | -323.311 | 34 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.6 | element 15 |
| 27 | -44 | 0.66 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | 0.6425225 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
