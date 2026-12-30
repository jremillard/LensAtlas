# Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.6

- lens: US7106520B2/embodiment-3
- source: US7106520B2
- example: Embodiment 3, table 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 16.4 to 43.7
- f_number: 4 to 5.6
- half_field_deg: 42.1 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 13 elements
and 2 aspheric surfaces. The focal length is 16.4 to 43.7 mm at f/4 to 5.6, with a half field of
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

| position | focal length | F-number | half field (deg) | d8 | s8 | d13 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 4 | 42.1 | 42.81 | 41.41 | 3.46 | 15.4 | 37.02 |
| 2 | 22.6 | 4.2 | 32.5 | 25.2 | 23.8 | 6.88 | 11.98 | 42.2 |
| 3 | 32 | 4.9 | 23.8 | 12.15 | 10.75 | 12.01 | 6.85 | 49.59 |
| 4 | 43.7 | 5.6 | 17.9 | 4.4 | 3 | 16.86 | 2 | 59.67 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.799 | 1.66 | 1.7725 / 49.6 | element 1 |
| 2 | 16.076 | 9.38 | air |  |
| 3 | 607.468 | 1.5 | 1.72916 / 54.7 | element 2 |
| 4 | 26.97 | 2.64 | air |  |
| 5 | 42.654 | 2.22 | 1.52538 / 56.3 | element 3 |
| 6 | 34.745 | 3.84 | air | asphere |
| 7 | 90.42 | 4.35 | 1.80518 / 25.4 | element 4 |
| 8 | -192.864 | d8 | air |  |
| 9 | 51.831 | 3.5 | 1.48749 / 70.2 | element 5 |
| 10 | -43.865 | 1.86 | air |  |
| 11 | 35.592 | 4.8 | 1.48749 / 70.2 | element 6 |
| 12 | -23.007 | 1.3 | 1.65199 / 33.6 | element 7 |
| 13 | -102.151 | d13 | air |  |
| 14 | -51.739 | 2.35 | 1.80518 / 25.4 | element 8 |
| 15 | -16.71 | 1.2 | 1.762 / 40.4 | element 9 |
| 16 | 94.531 | d16 | air |  |
| 17 | 108.561 | 0.1 | 1.52972 / 42.7 | element 10, asphere |
| 18 | 108.561 | 4.49 | 1.618 / 63.4 | element 11 |
| 19 | -30.142 | 0.23 | air |  |
| 20 | -256.211 | 1.3 | 1.801 / 35 | element 12 |
| 21 | 21.927 | 5.62 | 1.48749 / 70.2 | element 13 |
| 22 | -52.38 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -2.3784E-05 | -3.1853E-09 | -1.2123E-10 |
| 17 | -1 | -1.5466E-05 | 6.8345E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | Embodiment 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.02 | mm | 0.14 | printed | Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 22.6 | mm | 0.0904 | printed | Embodiment 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 42.2 | mm | 0.14 | printed | Embodiment 3, table 3 in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | Embodiment 3, table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.59 | mm | 0.14 | printed | Embodiment 3, table 3 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 3, table 3 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 59.67 | mm | 0.14 | printed | Embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
