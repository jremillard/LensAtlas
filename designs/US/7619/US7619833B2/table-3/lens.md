# Projection lens, 15 elements, 15.93 mm, f/2.29

- lens: US7619833B2/table-3
- source: US7619833B2
- example: Table 3 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 32.995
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
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.995 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.649 | 2.7 | 1.834 / 37.34 | element 1 |
| 2 | 202.227 | 1.02 | air |  |
| 3 | 38.659 | 1.2 | 1.834 / 37.34 | element 2 |
| 4 | 11.681 | 4.81 | air |  |
| 5 | 223.902 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 22.572 | 3.63 | air |  |
| 7 | -28.346 | 1.5 | 1.834 / 37.34 | element 4 |
| 8 | 67.233 | 6.1 | 1.6727 / 32.17 | element 5 |
| 9 | -25.129 | 0.2 | air |  |
| 10 | -544.807 | 3.33 | 1.8042 / 46.5 | element 6 |
| 11 | -36.855 | 7.07 | air |  |
| 12 | -19.982 | 3.07 | 1.497 / 81.61 | element 7 |
| 13 | -17.277 | 28.34 | air |  |
| 14 | -160.352 | 3.32 | 1.497 / 81.61 | element 8 |
| 15 | -26.279 | 0.2 | air |  |
| 16 | -390.587 | 2.35 | 1.8061 / 33.27 | element 9 |
| 17 | -49.798 | 2.39 | air |  |
| 18 | -20.856 | 1 | 1.834 / 37.34 | element 10 |
| 19 | 19.832 | 5.59 | 1.6727 / 32.17 | element 11 |
| 20 | -83.973 | 0.2 | air |  |
| 21 | 40.542 | 6.44 | 1.497 / 81.61 | element 12 |
| 22 | -24.342 | 0.21 | air |  |
| 23 | 53.455 | 1.2 | 1.834 / 37.34 | element 13 |
| 24 | 17.134 | 7.37 | 1.48749 / 70.45 | element 14 |
| 25 | -89.08 | 34 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 27 | -44 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | 0.623779 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
