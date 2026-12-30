# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7623304B2/table-12
- source: US7623304B2
- example: Table 12 in text.md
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
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.036 | 1.2 | 1.8061 / 40.73 | element 1 |
| 2 | 14.995 | 4.34 | air |  |
| 3 | 67.902 | 3.71 | 1.702 / 40.18 | element 2 |
| 4 | -71.504 | 0.2 | air |  |
| 5 | 41.502 | 1.2 | 1.8042 / 46.49 | element 3 |
| 6 | 13.945 | 3.1 | air |  |
| 7 | 824.499 | 1.2 | 1.8042 / 46.49 | element 4 |
| 8 | 23.579 | 8.04 | air |  |
| 9 | 214.283 | 3.6 | 1.51742 / 52.16 | element 5 |
| 10 | -35.156 | 2.26 | air |  |
| 11 | -18.543 | 3.85 | 1.48749 / 70.45 | element 6 |
| 12 | -15.104 | 0.2 | air |  |
| 13 | 40.202 | 3.01 | 1.84666 / 23.78 | element 7 |
| 14 | 155.487 | 18.77 | air |  |
| 15 | -27.788 | 1.2 | 1.8061 / 40.73 | element 8 |
| 16 | 26.727 | 6.88 | 1.48749 / 70.45 | element 9 |
| 17 | -26.546 | 1.08 | air |  |
| 18 | 39.821 | 5.77 | 1.48749 / 70.45 | element 10 |
| 19 | -30.496 | 0.2 | air |  |
| 20 | 57.481 | 1.2 | 1.834 / 37.35 | element 11 |
| 21 | 18.66 | 6.48 | 1.48749 / 70.45 | element 12 |
| 22 | -114.639 | 34 | air |  |
| 23 | 35 | 20 | 1.5168 / 64.2 | element 13 |
| 24 | infinity | 0.63 | air |  |
| 25 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 26 | infinity | 0.6521705 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
