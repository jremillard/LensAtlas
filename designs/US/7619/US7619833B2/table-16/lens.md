# Projection lens, 14 elements, 15.93 mm, f/2.29

- lens: US7619833B2/table-16
- source: US7619833B2
- example: Table 16 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 33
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
- Half field: 33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.494 | 2.96 | 1.7725 / 49.65 | element 1 |
| 2 | 161.848 | 0.2 | air |  |
| 3 | 30.909 | 1.2 | 1.834 / 37.35 | element 2 |
| 4 | 11.845 | 4.86 | air |  |
| 5 | 290.773 | 1.2 | 1.713 / 53.93 | element 3 |
| 6 | 21.069 | 3.94 | air |  |
| 7 | -30.059 | 2.14 | 1.84666 / 23.78 | element 4 |
| 8 | 14.561 | 8.7 | 1.7552 / 27.52 | element 5 |
| 9 | -29.191 | 2.8 | air |  |
| 10 | 160.197 | 3.72 | 1.80518 / 25.46 | element 6 |
| 11 | -45.177 | 4.19 | air |  |
| 12 | -20.693 | 3.15 | 1.48749 / 70.45 | element 7 |
| 13 | -17.85 | 21.12 | air |  |
| 14 | -128.543 | 3.15 | 1.713 / 53.93 | element 8 |
| 15 | -24.836 | 1.22 | air |  |
| 16 | -19.404 | 1 | 1.8042 / 46.49 | element 9 |
| 17 | 22.262 | 5.49 | 1.48749 / 70.45 | element 10 |
| 18 | -30.362 | 5.78 | air |  |
| 19 | 63.456 | 5.89 | 1.48749 / 70.45 | element 11 |
| 20 | -23.572 | 0.2 | air |  |
| 21 | 38.093 | 1.2 | 1.801 / 34.97 | element 12 |
| 22 | 17.206 | 6.4 | 1.48749 / 70.45 | element 13 |
| 23 | -596.424 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.65 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6384702 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
