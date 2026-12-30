# Zoom lens, 16 elements, 82 to 195 mm, f/2.8

- lens: US5059007A/example-2
- source: US5059007A
- example: Example 2 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 195
- f_number: 2.8
- half_field_deg: 14.75 to 6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Internally focusing zoom lens". It has 16
elements with spherical surfaces only. The focal length is 82 to 195 mm at f/2.8, with a half field
of 14.75 to 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d9 | d14 | d17 | d29 |
|---|---|---|---|---|---|---|
| 1 | 82 | 14.75 | 18.702 | 26.043 | 17.6 | 39.71935 |
| 2 | 135 | not given | 45.804 | 14.436 | 2.104 | 39.72271 |
| 3 | 195 | 6 | 59.141 | 0.832 | 2.371 | 39.72708 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.22 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 65.64 | 0.1 | air |  |
| 3 | 65.34 | 11.8 | 1.497 / 81.6 | element 2 |
| 4 | -453.37 | 0.15 | air |  |
| 5 | 89.1 | 6.8 | 1.497 / 81.6 | element 3 |
| 6 | 1112.94 | 2.033 | air |  |
| 7 | 1303.27 | 4.2 | 1.80518 / 25.4 | element 4 |
| 8 | -215.91 | 2.8 | 1.67003 / 47.3 | element 5 |
| 9 | 149.41 | d9 | air |  |
| 10 | -180.26 | 1.4 | 1.804 / 46.6 | element 6 |
| 11 | 47.34 | 5.25 | air |  |
| 12 | -54.09 | 1.4 | 1.60311 / 60.7 | element 7 |
| 13 | 51.31 | 4.3 | 1.84666 / 23.9 | element 8 |
| 14 | -813.65 | d14 | air |  |
| 15 | 138.18 | 7.3 | 1.497 / 81.6 | element 9 |
| 16 | -33.75 | 1.4 | 1.834 / 37.2 | element 10 |
| 17 | -52.92 | d17 | air |  |
| 18 | 56.19 | 5.43 | 1.804 / 46.6 | element 11 |
| 19 | 335.01 | 8 | air |  |
| 20 | 48.12 | 3.04 | 1.7725 / 49.6 | element 12 |
| 21 | 80.63 | 4.27 | air |  |
| 22 | -1129.31 | 5.02 | 1.80518 / 25.4 | element 13 |
| 23 | 41.68 | 14.35 | air |  |
| 24 | 160.36 | 4.47 | 1.6223 / 53.2 | element 14 |
| 25 | -72.79 | 21.53 | air |  |
| 26 | -41.18 | 1.66 | 1.7725 / 49.6 | element 15 |
| 27 | -91.11 | 3 | air |  |
| 28 | 70.09 | 3.8 | 1.72 / 50.2 | element 16 |
| 29 | 387.33 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For an object at 1.8 m the space behind surface 6 grows from 2.033 to 18.074.
- The table was read by an AI from the text of the patent and traced before it was taken.
