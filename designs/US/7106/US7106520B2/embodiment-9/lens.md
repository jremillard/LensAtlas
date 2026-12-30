# Zoom lens, 14 elements, 16.3 to 43.7 mm, f/3.2 to 4.6

- lens: US7106520B2/embodiment-9
- source: US7106520B2
- example: Embodiment 9, table 9 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 16.3 to 43.7
- f_number: 3.2 to 4.6
- half_field_deg: 42.2 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 14 elements
and 2 aspheric surfaces. The focal length is 16.3 to 43.7 mm at f/3.2 to 4.6, with a half field of
42.2 to 17.9 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d8 | s8 | d15 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.3 | 3.2 | 42.2 | 52.33 | 50.83 | 2.14 | 15.4 | 38.14 |
| 2 | 22.6 | 3.5 | 32.6 | 30.74 | 29.24 | 5.31 | 12.23 | 43.21 |
| 3 | 31.89 | 4 | 24 | 14.81 | 13.31 | 10.17 | 7.37 | 50.06 |
| 4 | 43.7 | 4.6 | 17.9 | 4.9 | 3.4 | 15.24 | 2.3 | 59.33 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 1.6 | 1.7725 / 49.6 | element 1 |
| 2 | 18.043 | 11.17 | air |  |
| 3 | 626.03 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 27.506 | 3.93 | air |  |
| 5 | 47.906 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 37.86 | 5.69 | air | asphere |
| 7 | 142.427 | 2.99 | 1.80518 / 25.4 | element 4 |
| 8 | -164.92 | d8 | air |  |
| 9 | 388.486 | 1.48 | 1.58913 / 61.2 | element 5 |
| 10 | -328.902 | 0.2 | air |  |
| 11 | 83.05 | 2.97 | 1.48749 / 70.2 | element 6 |
| 12 | -57.083 | 0.5 | air |  |
| 13 | 34.155 | 5.29 | 1.48749 / 70.2 | element 7 |
| 14 | -28.116 | 1.3 | 1.6668 / 33 | element 8 |
| 15 | -112.249 | d15 | air |  |
| 16 | -77.431 | 2.69 | 1.80518 / 25.4 | element 9 |
| 17 | -20.892 | 1.2 | 1.762 / 40.1 | element 10 |
| 18 | 81.895 | d18 | air |  |
| 19 | 313.107 | 0.1 | 1.52972 / 42.7 | element 11, asphere |
| 20 | 313.107 | 4.76 | 1.58913 / 61.2 | element 12 |
| 21 | -31.16 | 0.1 | air |  |
| 22 | 124.786 | 1.3 | 1.8061 / 33.3 | element 13 |
| 23 | 18.222 | 5.26 | 1.48749 / 70.2 | element 14 |
| 24 | -144.055 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -1.8163E-05 | -1.3623E-09 | -5.5096E-11 |
| 19 | -1 | -1.0883E-05 | 2.9355E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.3 | mm | 0.0652 | printed | Embodiment 9, table 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.14 | mm | 0.14 | printed | Embodiment 9, table 9 in text.md |
| f_2 | focal length | position 2 | 22.6 | mm | 0.0904 | printed | Embodiment 9, table 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.21 | mm | 0.14 | printed | Embodiment 9, table 9 in text.md |
| f_3 | focal length | position 3 | 31.89 | mm | 0.128 | printed | Embodiment 9, table 9 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.06 | mm | 0.14 | printed | Embodiment 9, table 9 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 9, table 9 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 59.33 | mm | 0.14 | printed | Embodiment 9, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
