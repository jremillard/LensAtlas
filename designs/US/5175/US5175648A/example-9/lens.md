# Zoom lens, 9 elements, 36.01 to 87.27 mm, f/3.67 to 8

- lens: US5175648A/example-9
- source: US5175648A
- example: Example 9 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.01 to 87.27
- f_number: 3.67 to 8
- half_field_deg: 30.99 to 13.92
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 36.01 to 87.27 mm at f/3.67 to 8, with a half field of 30.99 to 13.92
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.01 | 3.67 | 30.99 | 8.72 | 9.33 | 12.05079 |
| 2 | 56 | not given | not given | 3.86 | 5.85 | 26.16078 |
| 3 | 87.27 | 8 | 13.92 | 0.6 | 3.2 | 48.01951 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.351 | 1 | 1.816 / 46.6 | element 1 |
| 2 | 59.807 | 1.51 | air |  |
| 3 | 37.006 | 2.5 | 1.71736 / 29.5 | element 2 |
| 4 | 214.845 | d4 | air |  |
| 5 | 39.443 | 2.5 | 1.62374 / 47.1 | element 3 |
| 6 | -492.717 | 0.3 | air |  |
| 7 | 21.979 | 3 | 1.54072 / 47.2 | element 4 |
| 8 | -124.547 | 1 | air | asphere |
| 9 | -59.378 | 0.8 | 1.72825 / 28.5 | element 5 |
| 10 | 21.589 | 7.78 | 1.51633 / 64.1 | element 6 |
| 11 | -20.126 | d11 | air |  |
| 12 | -57.175 | 1.5 | 1.492 / 57 | element 7, asphere |
| 13 | -63.605 | 1 | air |  |
| 14 | 182.052 | 4 | 1.76182 / 26.6 | element 8 |
| 15 | -58.394 | 3.8 | air |  |
| 16 | -11.508 | 1.2 | 1.741 / 52.7 | element 9 |
| 17 | -197.441 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 6.33917 | 4.16499E-05 | 1.40912E-07 |
| 12 | -10.0555 | 3.20941E-05 | 4.29281E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.01 | mm | 0.144 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 56 | mm | 0.224 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 87.27 | mm | 0.349 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
