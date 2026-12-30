# Zoom lens, 13 elements, 16.4 to 43.7 mm, f/4 to 5.8

- lens: US7106520B2/embodiment-2
- source: US7106520B2
- example: Embodiment 2, table 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 16.4 to 43.7
- f_number: 4 to 5.8
- half_field_deg: 42.1 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 13 elements
and 2 aspheric surfaces. The focal length is 16.4 to 43.7 mm at f/4 to 5.8, with a half field of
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
| 1 | 16.4 | 4 | 42.1 | 43.78 | 42.28 | 3.82 | 15.4 | 37 |
| 2 | 22.61 | 4.3 | 32.4 | 25.96 | 24.46 | 7.1 | 12.11 | 42.36 |
| 3 | 32 | 4.9 | 23.8 | 12.76 | 11.26 | 12.04 | 7.18 | 50.01 |
| 4 | 43.7 | 5.8 | 17.9 | 4.9 | 3.4 | 16.92 | 2.3 | 60.07 |

d8 is the whole space behind surface 8. s8 is the part of it in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.318 | 1.6 | 1.7725 / 49.6 | element 1 |
| 2 | 16.009 | 9.49 | air |  |
| 3 | 385.443 | 1.5 | 1.713 / 53.9 | element 2 |
| 4 | 26.268 | 2.66 | air |  |
| 5 | 42.801 | 2.2 | 1.52538 / 56.3 | element 3 |
| 6 | 35.253 | 4.06 | air | asphere |
| 7 | 99.923 | 3.22 | 1.80518 / 25.4 | element 4 |
| 8 | -163.364 | d8 | air |  |
| 9 | 51.556 | 2.82 | 1.48749 / 70.2 | element 5 |
| 10 | -43.211 | 1.44 | air |  |
| 11 | 36.582 | 4.61 | 1.48749 / 70.2 | element 6 |
| 12 | -23.153 | 1.3 | 1.64769 / 33.8 | element 7 |
| 13 | -106.046 | d13 | air |  |
| 14 | -51.251 | 2.37 | 1.80518 / 25.4 | element 8 |
| 15 | -16.159 | 1.4 | 1.762 / 40.1 | element 9 |
| 16 | 98.084 | d16 | air |  |
| 17 | 116.716 | 0.24 | 1.52972 / 42.7 | element 10, asphere |
| 18 | 116.716 | 4.16 | 1.62041 / 60.3 | element 11 |
| 19 | -30.88 | 0.1 | air |  |
| 20 | -302.393 | 1.3 | 1.8061 / 33.3 | element 12 |
| 21 | 22.199 | 5.69 | 1.48749 / 70.2 | element 13 |
| 22 | -51.46 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1 | -2.4974E-05 | -2.1336E-09 | -1.4338E-10 |
| 17 | -1 | -1.5242E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | Embodiment 2, table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37 | mm | 0.14 | printed | Embodiment 2, table 2 in text.md |
| f_2 | focal length | position 2 | 22.61 | mm | 0.0904 | printed | Embodiment 2, table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 42.36 | mm | 0.14 | printed | Embodiment 2, table 2 in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | Embodiment 2, table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.01 | mm | 0.14 | printed | Embodiment 2, table 2 in text.md |
| f_4 | focal length | position 4 | 43.7 | mm | 0.175 | printed | Embodiment 2, table 2 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 60.07 | mm | 0.14 | printed | Embodiment 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 12 is printed as 23.153; the minus sign is lost: with -23.153 the four focal
  lengths and back focuses fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
