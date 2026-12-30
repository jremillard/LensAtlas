# Projection lens, 15 elements, 15.93 mm, f/2.29

- lens: US7619833B2/table-2
- source: US7619833B2
- example: Table 2 in text.md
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
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.995 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.126 | 3.09 | 1.5168 / 64.2 | element 1 |
| 2 | 407.176 | 1.18 | air |  |
| 3 | 34.937 | 1.2 | 1.80518 / 25.46 | element 2 |
| 4 | 11.134 | 4.93 | air |  |
| 5 | 360.911 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 22.952 | 3.11 | air |  |
| 7 | -38.666 | 1.8 | 1.8042 / 46.5 | element 4 |
| 8 | 35.034 | 6.53 | 1.61293 / 36.97 | element 5 |
| 9 | -23.535 | 0.2 | air |  |
| 10 | -815.522 | 5.1 | 1.80518 / 25.46 | element 6 |
| 11 | -42.399 | 3.69 | air |  |
| 12 | -20.797 | 3.94 | 1.497 / 81.61 | element 7 |
| 13 | -17.121 | 27.57 | air |  |
| 14 | -44.973 | 3.01 | 1.497 / 81.61 | element 8 |
| 15 | -21.86 | 0.2 | air |  |
| 16 | -518.124 | 3.38 | 1.8042 / 46.5 | element 9 |
| 17 | -51.115 | 2.72 | air |  |
| 18 | -18.132 | 1 | 1.8045 / 39.64 | element 10 |
| 19 | 24.995 | 5.67 | 1.62004 / 36.3 | element 11 |
| 20 | -39.878 | 0.2 | air |  |
| 21 | 59.652 | 6.1 | 1.497 / 81.61 | element 12 |
| 22 | -22.8 | 0.2 | air |  |
| 23 | 55.783 | 1.2 | 1.8061 / 33.27 | element 13 |
| 24 | 17.773 | 7.07 | 1.48749 / 70.45 | element 14 |
| 25 | -115.984 | 34 | air |  |
| 26 | -100 | 3 | 1.7725 / 49.62 | element 15 |
| 27 | -44 | 0.63 | air |  |
| 28 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 29 | infinity | 0.6151996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
