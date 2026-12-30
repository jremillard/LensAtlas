# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-18
- source: US7623304B2
- example: Table 18 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 33.01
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
- Half field: 33.01 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.637 | 1.2 | 1.80518 / 25.46 | element 1 |
| 2 | 13.817 | 5.58 | air |  |
| 3 | 227.218 | 3.47 | 1.69895 / 30.05 | element 2 |
| 4 | -48.099 | 0.2 | air |  |
| 5 | 794.448 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 17.529 | 2.48 | air |  |
| 7 | 177.769 | 1.2 | 1.8042 / 46.49 | element 4 |
| 8 | 29.046 | 7.3 | air |  |
| 9 | 386.847 | 3.98 | 1.56883 / 56.04 | element 5 |
| 10 | -30.317 | 2.47 | air |  |
| 11 | -17.338 | 3.49 | 1.48749 / 70.45 | element 6 |
| 12 | -15.381 | 9.11 | air |  |
| 13 | 52.31 | 3.15 | 1.80518 / 25.46 | element 7 |
| 14 | -6028.067 | 18.21 | air |  |
| 15 | -59.436 | 6.68 | 1.8061 / 40.73 | element 8 |
| 16 | 23.333 | 5.17 | 1.48749 / 70.45 | element 9 |
| 17 | -37.431 | 5.71 | air |  |
| 18 | 33.512 | 5.55 | 1.48749 / 70.45 | element 10 |
| 19 | -40.338 | 1.2 | air |  |
| 20 | 39.729 | 1.2 | 1.80518 / 25.46 | element 11 |
| 21 | 20.288 | 1.01 | air |  |
| 22 | 27.6 | 4.73 | 1.48749 / 70.45 | element 12 |
| 23 | -151.166 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6328308 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
