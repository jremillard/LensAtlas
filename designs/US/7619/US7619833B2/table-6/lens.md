# Projection lens, 14 elements, 15.96 mm, f/2.29

- lens: US7619833B2/table-6
- source: US7619833B2
- example: Table 6 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.96
- f_number: 2.29
- half_field_deg: 32.955
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.96 mm at f/2.29. The last two surfaces are the cover glass of the display.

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
| 1 | 41.354 | 3.61 | 1.62041 / 60.34 | element 1 |
| 2 | 262.482 | 0.2 | air |  |
| 3 | 36.681 | 1.23 | 1.8042 / 46.5 | element 2 |
| 4 | 11.607 | 4.41 | air |  |
| 5 | 58.769 | 1.24 | 1.7725 / 49.62 | element 3 |
| 6 | 18.259 | 3.87 | air |  |
| 7 | -29.318 | 4 | 1.8061 / 40.73 | element 4 |
| 8 | 14.644 | 8.2 | 1.744 / 44.9 | element 5 |
| 9 | -28.264 | 0.88 | air |  |
| 10 | -706.626 | 3.87 | 1.80518 / 25.46 | element 6 |
| 11 | -50.764 | 7.8 | air |  |
| 12 | -19.287 | 3.25 | 1.5168 / 64.2 | element 7 |
| 13 | -16.804 | 21.43 | air |  |
| 14 | 107.312 | 4 | 1.5168 / 64.2 | element 8 |
| 15 | -25.637 | 1.87 | air |  |
| 16 | -19.207 | 1.25 | 1.7725 / 49.62 | element 9 |
| 17 | 20.914 | 5.93 | 1.5168 / 64.2 | element 10 |
| 18 | -35.122 | 1.05 | air |  |
| 19 | 41.129 | 6.56 | 1.48749 / 70.45 | element 11 |
| 20 | -23.412 | 0.21 | air |  |
| 21 | 49.549 | 1.49 | 1.8061 / 40.73 | element 12 |
| 22 | 15.895 | 7.95 | 1.5168 / 64.2 | element 13 |
| 23 | -624.138 | 34.62 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6312538 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.96 | mm | 0.0638 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
