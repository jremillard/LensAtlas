# Zoom lens, 10 elements, 29.07 to 78.17 mm, f/3.23 to 7.73

- lens: US5175648A/example-1
- source: US5175648A
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.07 to 78.17
- f_number: 3.23 to 7.73
- half_field_deg: 36.65 to 15.47
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 29.07 to 78.17 mm at f/3.23 to 7.73, with a half field of 36.65 to
15.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 29.07 | 3.23 | 36.65 | 9.61 | 9.84 | 8.3 |
| 2 | 47.99 | not given | not given | 4.79 | 5.56 | 23.04 |
| 3 | 78.17 | 7.73 | 15.47 | 0.6 | 3.2 | 44.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.76 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 53.532 | 0.2 | air |  |
| 3 | 28.945 | 1 | 1.8061 / 40.9 | element 2 |
| 4 | 15.444 | 1.83 | air |  |
| 5 | 18.976 | 5 | 1.6727 / 32.1 | element 3 |
| 6 | 110.934 | d6 | air |  |
| 7 | 22.163 | 3.5 | 1.51633 / 64.1 | element 4 |
| 8 | -131.532 | 0.3 | air |  |
| 9 | 27.197 | 1.5 | 1.492 / 57 | element 5 |
| 10 | 32.606 | 1 | air | asphere |
| 11 | 81.793 | 1.93 | 1.72825 / 28.5 | element 6 |
| 12 | 15.868 | 6.62 | 1.51633 / 64.1 | element 7 |
| 13 | -19.138 | d13 | air |  |
| 14 | -34.284 | 1.5 | 1.492 / 57 | element 8, asphere |
| 15 | -38.543 | 1 | air |  |
| 16 | -540.102 | 5.5 | 1.76182 / 26.6 | element 9 |
| 17 | -34.974 | 3.4 | air |  |
| 18 | -11.748 | 1.2 | 1.7725 / 49.6 | element 10 |
| 19 | 1029.209 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 6.90687 | 3.08614E-05 | 2.18977E-07 |
| 14 | 2.35564 | 5.94004E-05 | 4.35857E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.07 | mm | 0.116 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.3 | mm | 0.07 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 47.99 | mm | 0.192 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 23.04 | mm | 0.07 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 78.17 | mm | 0.313 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 44.24 | mm | 0.07 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
