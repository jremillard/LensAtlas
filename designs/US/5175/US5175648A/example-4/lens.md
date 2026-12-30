# Zoom lens, 10 elements, 35.99 to 87.23 mm, f/3.69 to 8

- lens: US5175648A/example-4
- source: US5175648A
- example: Example 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.99 to 87.23
- f_number: 3.69 to 8
- half_field_deg: 31 to 13.93
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 35.99 to 87.23 mm at f/3.69 to 8, with a half field of 31 to 13.93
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 35.99 | 3.69 | 31 | 8.76 | 8.65 | 12.9 |
| 2 | 56 | not given | not given | 4.36 | 5.26 | 27.83 |
| 3 | 87.23 | 8 | 13.93 | 0.6 | 3.2 | 49.18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.649 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 164.447 | 0.2 | air |  |
| 3 | 29.342 | 1 | 1.8061 / 40.9 | element 2 |
| 4 | 15.55 | 1.73 | air |  |
| 5 | 18.512 | 5 | 1.71736 / 29.5 | element 3 |
| 6 | 42.005 | d6 | air |  |
| 7 | 26.65 | 3.5 | 1.6968 / 55.5 | element 4 |
| 8 | 826.088 | 0.3 | air |  |
| 9 | 27.985 | 1.5 | 1.492 / 57 | element 5 |
| 10 | 41.512 | 1 | air | asphere |
| 11 | 75.464 | 1.97 | 1.72825 / 28.5 | element 6 |
| 12 | 15.039 | 6.69 | 1.51633 / 64.1 | element 7 |
| 13 | -20.141 | d13 | air |  |
| 14 | -40.127 | 1.5 | 1.492 / 57 | element 8, asphere |
| 15 | -54.365 | 1 | air |  |
| 16 | -308.138 | 5.5 | 1.76182 / 26.6 | element 9 |
| 17 | -31.543 | 3.4 | air |  |
| 18 | -11.965 | 1.2 | 1.7725 / 49.6 | element 10 |
| 19 | -272.722 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 3.24822 | 3.64966E-05 | 2.19988E-07 |
| 14 | 8.74955 | 7.09209E-05 | 4.32173E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.99 | mm | 0.144 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.9 | mm | 0.07 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 56 | mm | 0.224 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.83 | mm | 0.07 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 87.23 | mm | 0.349 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.18 | mm | 0.07 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
