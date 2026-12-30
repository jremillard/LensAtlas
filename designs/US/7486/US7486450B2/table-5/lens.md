# Projection lens, 13 elements, 15.93 mm, f/2.29

- lens: US7486450B2/table-5
- source: US7486450B2
- example: Table 5 in text.md
- type: projection lens
- elements: 13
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
screen side to the display. It has 13 elements with spherical surfaces only. The focal length is
15.93 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.01 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.346 | 3.2 | 1.48749 / 70.45 | element 1 |
| 2 | -629.938 | 0.2 | air |  |
| 3 | 32.213 | 1.2 | 1.8042 / 46.5 | element 2 |
| 4 | 14.319 | 3.75 | air |  |
| 5 | 95.988 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 16.964 | 3.49 | air |  |
| 7 | -92.076 | 1.2 | 1.8042 / 46.5 | element 4 |
| 8 | 25.965 | 6.9 | 1.6727 / 32.17 | element 5 |
| 9 | -22.386 | 2.69 | air |  |
| 10 | -15.853 | 2.8 | 1.80518 / 25.46 | element 6 |
| 11 | -25.181 | 2.68 | air |  |
| 12 | -44.259 | 5.53 | 1.64769 / 33.84 | element 7 |
| 13 | -22.308 | 23.88 | air |  |
| 14 | -208.291 | 5.2 | 1.48749 / 70.45 | element 8 |
| 15 | -27.81 | 4.78 | air |  |
| 16 | 112.109 | 4.84 | 1.48749 / 70.45 | element 9 |
| 17 | -19.103 | 8.14 | 1.8061 / 33.27 | element 10 |
| 18 | 74.225 | 0.75 | air |  |
| 19 | 47.892 | 6.6 | 1.58144 / 40.89 | element 11 |
| 20 | -32.456 | 0.2 | air |  |
| 21 | 36.851 | 1.4 | 1.8042 / 46.5 | element 12 |
| 22 | 17.133 | 5.95 | 1.5168 / 64.2 | element 13 |
| 23 | -387.173 | 34.66 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | 0.643472 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.93 | mm | 0.0637 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
