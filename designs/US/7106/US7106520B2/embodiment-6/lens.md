# Zoom lens, 12 elements, 16.4 to 43.7 mm, f/4 to 5.7

- lens: US7106520B2/embodiment-6
- source: US7106520B2
- example: Embodiment 6, table 6 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 16.4 to 43.7
- f_number: 4 to 5.7
- half_field_deg: 42.1 to 17.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 12 elements
and 2 aspheric surfaces. The focal length is 16.4 to 43.7 mm at f/4 to 5.7, with a half field of
42.1 to 17.8 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 8, at the distance s8 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | s8 | d13 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 4 | 42.1 | 42.71 | 41.18 | 2.47 | 15.4 | 37 |
| 2 | 22.6 | 4.3 | 32.4 | 25.26 | 23.73 | 5.94 | 11.93 | 41.9 |
| 3 | 32 | 4.9 | 23.8 | 12.27 | 10.74 | 11 | 6.87 | 49.15 |
| 4 | 43.7 | 5.7 | 17.8 | 4.53 | 3 | 15.87 | 2 | 58.95 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.221 | 1.65 | 1.77 / 50.7 | element 1 |
| 2 | 15.957 | 9.57 | air |  |
| 3 | -1895.923 | 2.2 | 1.65 / 58.6 | element 2 |
| 4 | 26.869 | 2.15 | air |  |
| 5 | 41.167 | 2.13 | 1.52538 / 56.3 | element 3 |
| 6 | 33.886 | 3.47 | air | asphere |
| 7 | 80.11 | 2.72 | 1.80518 / 25.4 | element 4 |
| 8 | -270.1 | d8 | air |  |
| 9 | 54.935 | 2.66 | 1.51244 / 74.1 | element 5 |
| 10 | -47.097 | 5.04 | air |  |
| 11 | 32.917 | 3.39 | 1.48749 / 70.2 | element 6 |
| 12 | -22.029 | 1.3 | 1.64529 / 34 | element 7 |
| 13 | -86.817 | d13 | air |  |
| 14 | -46.169 | 2.19 | 1.805 / 25.7 | element 8 |
| 15 | -15.282 | 1.2 | 1.74779 / 38.7 | element 9 |
| 16 | 103.319 | d16 | air |  |
| 17 | 113.762 | 3.78 | 1.6017 / 62.2 | element 10, asphere |
| 18 | -28.977 | 0.1 | air |  |
| 19 | -156.84 | 1.2 | 1.77924 / 37.1 | element 11 |
| 20 | 21.194 | 5.3 | 1.48749 / 70.2 | element 12 |
| 21 | -47.996 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -2.417E-05 | -3.9618E-09 | -1.3876E-10 |
| 17 | -1 | -1.4656E-05 | 1.0445E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | Embodiment 6, table 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37 | mm | 0.14 | printed | Embodiment 6, table 6 in text.md |
| f_2 | focal length | position 2 | 22.6 | mm | 0.0904 | printed | Embodiment 6, table 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.9 | mm | 0.14 | printed | Embodiment 6, table 6 in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | Embodiment 6, table 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.15 | mm | 0.14 | printed | Embodiment 6, table 6 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 6, table 6 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 58.95 | mm | 0.14 | printed | Embodiment 6, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
