# Zoom lens, 12 elements, 16.4 to 43.7 mm, f/4.1 to 5.8

- lens: US7106520B2/embodiment-5
- source: US7106520B2
- example: Embodiment 5, table 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 16.4 to 43.7
- f_number: 4.1 to 5.8
- half_field_deg: 42.1 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 12 elements
and 2 aspheric surfaces. The focal length is 16.4 to 43.7 mm at f/4.1 to 5.8, with a half field of
42.1 to 17.9 degrees. The table gives 4 positions.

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
| 1 | 16.4 | 4.1 | 42.1 | 43.83 | 42.56 | 2.53 | 15.4 | 37 |
| 2 | 22.6 | 4.3 | 32.4 | 25.95 | 24.68 | 5.98 | 11.96 | 42.16 |
| 3 | 32 | 4.9 | 23.8 | 12.61 | 11.34 | 11.04 | 6.89 | 49.68 |
| 4 | 43.7 | 5.8 | 17.9 | 4.67 | 3.4 | 15.93 | 2 | 59.77 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.401 | 1.65 | 1.77149 / 49.8 | element 1 |
| 2 | 16.024 | 9.67 | air |  |
| 3 | -758.886 | 2.2 | 1.69724 / 55.5 | element 2 |
| 4 | 26.392 | 2.13 | air |  |
| 5 | 39.256 | 2.25 | 1.52538 / 56.3 | element 3 |
| 6 | 33.421 | 3.52 | air | asphere |
| 7 | 85.863 | 2.84 | 1.80518 / 25.4 | element 4 |
| 8 | -174.429 | d8 | air |  |
| 9 | 53.874 | 3.37 | 1.50486 / 80 | element 5 |
| 10 | -48.009 | 5.85 | air |  |
| 11 | 32.799 | 3.42 | 1.48749 / 70.2 | element 6 |
| 12 | -22.375 | 1.3 | 1.64498 / 34 | element 7 |
| 13 | -87.145 | d13 | air |  |
| 14 | -47.119 | 2.19 | 1.805 / 34 | element 8 |
| 15 | -15.637 | 1.2 | 1.75001 / 39.2 | element 9 |
| 16 | 106.761 | d16 | air |  |
| 17 | 113.933 | 3.94 | 1.59759 / 62.4 | element 10, asphere |
| 18 | -28.72 | 0.1 | air |  |
| 19 | -158.559 | 1.2 | 1.78817 / 37.1 | element 11 |
| 20 | 21.445 | 5.35 | 1.48749 / 70.2 | element 12 |
| 21 | -50.586 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -2.4821E-05 | -8.4918E-10 | -1.326E-10 |
| 17 | -1 | -1.5085E-05 | -1.9983E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | Embodiment 5, table 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37 | mm | 0.14 | printed | Embodiment 5, table 5 in text.md |
| f_2 | focal length | position 2 | 22.6 | mm | 0.0904 | printed | Embodiment 5, table 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 42.16 | mm | 0.14 | printed | Embodiment 5, table 5 in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | Embodiment 5, table 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.68 | mm | 0.14 | printed | Embodiment 5, table 5 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 5, table 5 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 59.77 | mm | 0.14 | printed | Embodiment 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
