# Projection lens, 14 elements, 15.95 mm, f/2.29

- lens: US7672065B2/table-4
- source: US7672065B2
- example: Table 4 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.95
- f_number: 2.29
- half_field_deg: 32.985
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Casio for a projector with a micromirror display (DMD). The rows run from the
screen side to the display. It has 14 elements with spherical surfaces only. The focal length is
15.95 mm at f/2.29. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.985 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.347 | 1.2 | 1.834 / 37.34 | element 1 |
| 2 | 15.21 | 4.78 | air |  |
| 3 | 191.532 | 3.01 | 1.80518 / 25.46 | element 2 |
| 4 | -41.224 | 0.2 | air |  |
| 5 | -95.223 | 1.2 | 1.7725 / 49.62 | element 3 |
| 6 | 14.94 | 4.85 | air |  |
| 7 | -32.233 | 1.4 | 1.80518 / 25.46 | element 4 |
| 8 | 19.101 | 7.67 | 1.72342 / 37.99 | element 5 |
| 9 | -33.224 | 0.36 | air |  |
| 10 | 599.879 | 3.94 | 1.80518 / 25.46 | element 6 |
| 11 | -36.665 | 4.33 | air |  |
| 12 | -20.869 | 3.6 | 1.5168 / 64.2 | element 7 |
| 13 | -17.536 | 29.28 | air |  |
| 14 | -211.059 | 3.37 | 1.5168 / 64.2 | element 8 |
| 15 | -20.603 | 2.28 | air |  |
| 16 | -16.124 | 1 | 1.8061 / 40.73 | element 9 |
| 17 | 21.068 | 6.22 | 1.59551 / 39.23 | element 10 |
| 18 | -30.035 | 0.2 | air |  |
| 19 | 42.487 | 6.64 | 1.497 / 81.61 | element 11 |
| 20 | -22.539 | 0.2 | air |  |
| 21 | 49.857 | 1.2 | 1.8061 / 40.73 | element 12 |
| 22 | 15.643 | 7.32 | 1.5168 / 64.2 | element 13 |
| 23 | -223.858 | 34 | air |  |
| 24 | -100 | 3 | 1.7725 / 49.62 | element 14 |
| 25 | -44 | 0.63 | air |  |
| 26 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 27 | infinity | 0.6185031 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.95 | mm | 0.0638 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is where the chief rays cross the axis at the when the light falls on the display as
  the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
