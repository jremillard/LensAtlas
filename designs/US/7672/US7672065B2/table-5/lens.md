# Projection lens, 14 elements, 15.97 mm, f/2.29

- lens: US7672065B2/table-5
- source: US7672065B2
- example: Table 5 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.97
- f_number: 2.29
- half_field_deg: 32.955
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
- Half field: 32.955 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.106 | 1.5 | 1.834 / 37.34 | element 1 |
| 2 | 14.894 | 4.44 | air |  |
| 3 | 95.965 | 3.05 | 1.80518 / 25.46 | element 2 |
| 4 | -48.411 | 0.2 | air |  |
| 5 | -1996.799 | 2.01 | 1.7725 / 49.62 | element 3 |
| 6 | 13.641 | 5.39 | air |  |
| 7 | -21.536 | 1.4 | 1.80518 / 25.46 | element 4 |
| 8 | 18.684 | 8.09 | 1.72342 / 37.99 | element 5 |
| 9 | -26.697 | 0.2 | air |  |
| 10 | 251.873 | 4.06 | 1.80518 / 25.46 | element 6 |
| 11 | -37.708 | 2.92 | air |  |
| 12 | -20.561 | 3.5 | 1.48749 / 70.45 | element 7 |
| 13 | -17.522 | 27.15 | air |  |
| 14 | -172.734 | 7.81 | 1.48749 / 70.45 | element 8 |
| 15 | -19.778 | 1.09 | air |  |
| 16 | -17.414 | 1 | 1.8061 / 40.73 | element 9 |
| 17 | 23.08 | 6.02 | 1.60342 / 38 | element 10 |
| 18 | -32.704 | 0.2 | air |  |
| 19 | 39.122 | 6.31 | 1.48749 / 70.45 | element 11 |
| 20 | -25.803 | 0.2 | air |  |
| 21 | 43.911 | 1.2 | 1.834 / 37.34 | element 12 |
| 22 | 16.217 | 7.23 | 1.48749 / 70.45 | element 13 |
| 23 | -169.264 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6309369 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.97 | mm | 0.0639 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
