# Projection lens, 14 elements, 15.93 mm, f/2.29

- lens: US7486450B2/table-6
- source: US7486450B2
- example: Table 6 in text.md
- type: projection lens
- elements: 14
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
- Half field: 33.005 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.751 | 3.18 | 1.48749 / 70.45 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 33.043 | 1.24 | 1.8042 / 46.5 | element 2 |
| 4 | 13.647 | 4.05 | air |  |
| 5 | 95.922 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 16.42 | 3.6 | air |  |
| 7 | -85.483 | 1.2 | 1.8042 / 46.5 | element 4 |
| 8 | 62.591 | 4.61 | 1.6398 / 34.57 | element 5 |
| 9 | -19.695 | 2.43 | air |  |
| 10 | -16.204 | 2.77 | 1.713 / 53.94 | element 6 |
| 11 | -22.105 | 6.45 | air |  |
| 12 | -21.019 | 5.9 | 1.7495 / 35.04 | element 7 |
| 13 | -19.087 | 31.21 | air |  |
| 14 | -42.812 | 5.2 | 1.48749 / 70.45 | element 8 |
| 15 | -23.589 | 0.2 | air |  |
| 16 | 78.117 | 5.8 | 1.48749 / 70.45 | element 9 |
| 17 | -20.355 | 1.4 | 1.7859 / 43.93 | element 10 |
| 18 | infinity | 0.2 | air |  |
| 19 | 32.412 | 4.68 | 1.5168 / 64.2 | element 11 |
| 20 | -58.965 | 2.62 | air |  |
| 21 | 78.293 | 3 | 1.8042 / 46.5 | element 12 |
| 22 | 16.655 | 5.48 | 1.5176 / 63.5 | element 13 |
| 23 | infinity | 34 | air |  |
| 24 | 35 | 20 | 1.5168 / 64.2 | element 14 |
| 25 | infinity | 0.66 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6257924 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5: the patent prints the radius -95.922. With that the focal length would be 13.12 mm.
  With 95.922 it is the printed 15.93 mm and the image falls in the same place as in the sister
  tables, so the minus sign is a misprint.
- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
