# Projection lens, 12 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-3
- source: US7623304B2
- example: Table 3 in text.md
- type: projection lens
- elements: 12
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
screen side to the display. It has 12 elements with spherical surfaces only. The focal length is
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
| 1 | 30.26 | 1.2 | 1.834 / 37.35 | element 1 |
| 2 | 14.55 | 5.34 | air |  |
| 3 | 746.768 | 3.69 | 1.51742 / 52.16 | element 2 |
| 4 | -36.892 | 0.2 | air |  |
| 5 | 556.942 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 19.974 | 2.25 | air |  |
| 7 | 75.049 | 1.2 | 1.8042 / 46.49 | element 4 |
| 8 | 28.881 | 6.41 | air |  |
| 9 | 107.803 | 4.4 | 1.54072 / 47.18 | element 5 |
| 10 | -33.114 | 2.42 | air |  |
| 11 | -18.186 | 3.42 | 1.48749 / 70.45 | element 6 |
| 12 | -15.806 | 10.32 | air |  |
| 13 | 46.393 | 3 | 1.80518 / 25.46 | element 7 |
| 14 | 486.433 | 15.5 | air |  |
| 15 | -44.724 | 2.29 | 1.834 / 37.35 | element 8 |
| 16 | 31.561 | 0.62 | air |  |
| 17 | 50.917 | 3.95 | 1.48749 / 70.45 | element 9 |
| 18 | -30.001 | 7.74 | air |  |
| 19 | 38.277 | 5.71 | 1.48749 / 70.45 | element 10 |
| 20 | -32.416 | 0.2 | air |  |
| 21 | 39.538 | 1.2 | 1.8061 / 33.27 | element 11 |
| 22 | 16.175 | 6.72 | 1.48749 / 70.45 | element 12 |
| 23 | -197.49 | 34.63 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | 0.6375022 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
