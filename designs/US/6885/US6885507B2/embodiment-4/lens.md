# Compact camera zoom lens with switching groups, 25-107 mm, embodiment 4

- lens: US6885507B2/embodiment-4
- source: US6885507B2
- example: Embodiment 4, table 4 in text.md
- type: compact camera zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 24.84 to 106.7
- f_number: 5 to 13.5
- half_field_deg: 41.8 to 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera zoom lens by PENTAX Corporation from the patent "Zoom lens system which covers a
wide angle range". It has 7 elements and 3 aspheric surfaces. The focal length is 24.84 to 106.7 mm
at f/5 to 13.5, with a half field of 41.8 to 11.5 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 24.84 | 5 | 41.8 | 2.7 | 10.9 | 8.5 |
| 2 | 50 | 8.7 | 24.1 | 2.7 | 3.67 | 36.35 |
| 3 | 70 | 11.3 | 17.1 | 0.3 | 4.56 | 46.97 |
| 4 | 106.7 | 13.5 | 11.5 | 0.3 | 2.5 | 81.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.829 | 1.4 | 1.883 / 40.8 | element 1 |
| 2 | 22.985 | 3.1 | 1.78472 / 25.7 | element 2 |
| 3 | -70.081 | d3 | air |  |
| 4 | 13.854 | 3.66 | 1.48749 / 70.2 | element 3 |
| 5 | -13.854 | 1.1 | 1.84666 / 23.8 | element 4 |
| 6 | -75.178 | 0.1 | air |  |
| 7 | 33.257 | 2.82 | 1.72752 / 40.3 | element 5 |
| 8 | -19.476 | d8 | air | stop, asphere |
| 9 | -393.927 | 2.66 | 1.58547 / 29.9 | element 6, asphere |
| 10 | -20.02 | 3.03 | air | asphere |
| 11 | -9.428 | 1.4 | 1.7725 / 49.6 | element 7 |
| 12 | 253.774 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.1393E-04 | -2.6409E-07 | 3.2823E-09 |
| 9 | 0 | 7.3887E-05 | 6.38E-07 | 3.3953E-09 |
| 10 | 0 | -2.1592E-05 | 1.7608E-06 | -1.4779E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.84 | mm | 0.0994 | printed | Embodiment 4, table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.4 | printed | Embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 4, table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36.35 | mm | 0.4 | printed | Embodiment 4, table 4 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 4, table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 46.97 | mm | 0.4 | printed | Embodiment 4, table 4 in text.md |
| f_4 | focal length | position 4 | 106.7 | mm | 0.427 | printed | Embodiment 4, table 4 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 81.55 | mm | 0.4 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is 0.40 mm behind surface 8.
- Between 50 and 70 mm the first two lens groups move closer together.
- The table was read by an AI from the text of the patent and traced before it was taken.
