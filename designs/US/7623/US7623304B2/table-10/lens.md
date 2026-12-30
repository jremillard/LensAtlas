# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-10
- source: US7623304B2
- example: Table 10 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.93
- f_number: 2.29
- half_field_deg: 33.005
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
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.122 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 14.045 | 5.09 | air |  |
| 3 | 87.269 | 3.74 | 1.6727 / 32.17 | element 2 |
| 4 | -55.482 | 0.2 | air |  |
| 5 | 147.328 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 14.505 | 3.49 | air |  |
| 7 | -94.574 | 1.2 | 1.713 / 53.93 | element 4 |
| 8 | 36.438 | 6.49 | air |  |
| 9 | -644.843 | 4.55 | 1.6968 / 55.48 | element 5 |
| 10 | -30.797 | 2.74 | air |  |
| 11 | -16.965 | 3.58 | 1.48749 / 70.45 | element 6 |
| 12 | -15.216 | 0.2 | air |  |
| 13 | 49.708 | 3.24 | 1.80518 / 25.46 | element 7 |
| 14 | 996.819 | 23.2 | air |  |
| 15 | -71.67 | 2.2 | 1.834 / 37.35 | element 8 |
| 16 | 21.186 | 4.82 | 1.48749 / 70.45 | element 9 |
| 17 | -37.944 | 8.52 | air |  |
| 18 | 37.949 | 5.54 | 1.5168 / 64.2 | element 10 |
| 19 | -35.101 | 0.2 | air |  |
| 20 | 46.301 | 1.2 | 1.834 / 37.35 | element 11 |
| 21 | 16.657 | 7.04 | 1.48749 / 70.45 | element 12 |
| 22 | -93.805 | 34 | air |  |
| 23 | -100 | 3 | 1.7725 / 49.65 | element 13 |
| 24 | -44 | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6334067 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 16 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
