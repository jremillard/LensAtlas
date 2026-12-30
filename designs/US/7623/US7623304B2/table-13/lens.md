# Projection lens, 12 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-13
- source: US7623304B2
- example: Table 13 in text.md
- type: projection lens
- elements: 12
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
screen side to the display. It has 12 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.929 | 1.2 | 1.80518 / 25.46 | element 1 |
| 2 | 14.147 | 5.73 | air |  |
| 3 | -313.656 | 3.36 | 1.84666 / 23.78 | element 2 |
| 4 | -38.384 | 0.2 | air |  |
| 5 | -840.261 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 15.572 | 10.36 | air |  |
| 7 | -1004.301 | 3.29 | 1.67003 / 47.19 | element 4 |
| 8 | -38.728 | 2.44 | air |  |
| 9 | -19.279 | 3.88 | 1.48749 / 70.45 | element 5 |
| 10 | -15.404 | 6.31 | air |  |
| 11 | 49.4 | 2.71 | 1.84666 / 23.78 | element 6 |
| 12 | 256.725 | 15.45 | air |  |
| 13 | -27.473 | 2.18 | 1.8061 / 40.73 | element 7 |
| 14 | 31.535 | 0.65 | air |  |
| 15 | 58.153 | 5.25 | 1.48749 / 70.45 | element 8 |
| 16 | -24.976 | 5.71 | air |  |
| 17 | 42.779 | 6.01 | 1.48749 / 70.45 | element 9 |
| 18 | -26.871 | 0.2 | air |  |
| 19 | 43.657 | 1.2 | 1.8061 / 33.27 | element 10 |
| 20 | 16.417 | 7.23 | 1.48749 / 70.45 | element 11 |
| 21 | -91.036 | 34 | air |  |
| 22 | -100 | 3 | 1.76182 / 26.61 | element 12 |
| 23 | -44 | 0.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | 0.633281 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
