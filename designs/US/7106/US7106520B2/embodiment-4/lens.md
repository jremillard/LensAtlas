# Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.7

- lens: US7106520B2/embodiment-4
- source: US7106520B2
- example: Embodiment 4, table 4 in text.md
- type: zoom lens
- elements: 13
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

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 13 elements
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

| position | focal length | F-number | half field (deg) | d8 | s8 | d13 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 4 | 42.1 | 43.42 | 42.24 | 2.91 | 15.4 | 37.04 |
| 2 | 22.59 | 4.3 | 32.4 | 25.68 | 24.5 | 6.39 | 11.92 | 42.09 |
| 3 | 32 | 4.9 | 23.8 | 12.45 | 11.27 | 11.5 | 6.81 | 49.5 |
| 4 | 43.7 | 5.7 | 17.8 | 4.59 | 3.41 | 16.31 | 2 | 59.63 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.101 | 1.5 | 1.76358 / 50.3 | element 1 |
| 2 | 15.95 | 9.81 | air |  |
| 3 | -1344.617 | 2.31 | 1.68759 / 56 | element 2 |
| 4 | 26.465 | 2.08 | air |  |
| 5 | 38.777 | 2.25 | 1.52538 / 56.3 | element 3 |
| 6 | 33.469 | 3.9 | air | asphere |
| 7 | 90.02 | 2.73 | 1.80518 / 25.4 | element 4 |
| 8 | -196.521 | d8 | air |  |
| 9 | 53.811 | 3.73 | 1.51455 / 74.2 | element 5 |
| 10 | -47.369 | 4.94 | air |  |
| 11 | 33.381 | 3.18 | 1.48749 / 70.2 | element 6 |
| 12 | -23.149 | 1.54 | 1.65824 / 33.8 | element 7 |
| 13 | -90.2 | d13 | air |  |
| 14 | -46.795 | 2.25 | 1.80518 / 25.5 | element 8 |
| 15 | -15.008 | 1.2 | 1.75235 / 38.1 | element 9 |
| 16 | 103.858 | d16 | air |  |
| 17 | 111.698 | 0.2 | 1.52972 / 42.7 | element 10, asphere |
| 18 | 111.698 | 3.98 | 1.60618 / 61.6 | element 11 |
| 19 | -30.179 | 0.1 | air |  |
| 20 | -259.734 | 1.2 | 1.79791 / 36.3 | element 12 |
| 21 | 21.132 | 5.35 | 1.48749 / 70.2 | element 13 |
| 22 | -52.28 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -2.49E-05 | -1.91E-09 | -1.39E-10 |
| 17 | -1 | -1.555E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | Embodiment 4, table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.04 | mm | 0.14 | printed | Embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 22.59 | mm | 0.0904 | printed | Embodiment 4, table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 42.09 | mm | 0.14 | printed | Embodiment 4, table 4 in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | Embodiment 4, table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.5 | mm | 0.14 | printed | Embodiment 4, table 4 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 4, table 4 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 59.63 | mm | 0.14 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
