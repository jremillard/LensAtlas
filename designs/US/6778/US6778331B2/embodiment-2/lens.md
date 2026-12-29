# Zoom lens, 12 elements, 77.25 to 289.96 mm, f/4.6 to 6.2

- lens: US6778331B2/embodiment-2
- source: US6778331B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.25 to 289.96
- f_number: 4.6 to 6.2
- half_field_deg: 16 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 77.25 to 289.96 mm at f/4.6 to 6.2, with a half field of 16 to
4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 77.25 | 4.6 | 16 | 2 | 30.45 | 57.761527 |
| 2 | 200 | 5.4 | 6 | 41.3 | 11.41 | 72.260109 |
| 3 | 289.96 | 6.2 | 4.2 | 47.65 | 2.5 | 86.542719 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.414 | 5.93 | 1.48749 / 70.2 | element 1 |
| 2 | 1192.266 | 0.1 | air |  |
| 3 | 87.97 | 1.6 | 1.80518 / 25.4 | element 2 |
| 4 | 55.4 | 1.22 | air |  |
| 5 | 68.652 | 6.09 | 1.51633 / 64.1 | element 3 |
| 6 | 3673.768 | d6 | air |  |
| 7 | -615.957 | 1.2 | 1.734 / 51.5 | element 4 |
| 8 | 19.297 | 4.73 | 1.80518 / 25.4 | element 5 |
| 9 | 55.66 | 2.82 | air |  |
| 10 | -52.89 | 1 | 1.8061 / 40.9 | element 6 |
| 11 | 212.377 | d11 | air |  |
| 12 | 37.843 | 4.8 | 1.51633 / 64.1 | element 7 |
| 13 | -104.394 | 0.1 | air |  |
| 14 | 25.137 | 5.46 | 1.48749 / 70.2 | element 8 |
| 15 | -283.029 | 1.1 | 1.80518 / 25.4 | element 9 |
| 16 | 43.698 | 0.2 | 1.527 / 43.7 | element 10 |
| 17 | 49.826 | 23.5 | air | asphere |
| 18 | 44.43 | 3.36 | 1.64769 / 33.8 | element 11 |
| 19 | -50.253 | 4.95 | air |  |
| 20 | -24.878 | 1.1 | 1.804 / 46.6 | element 12 |
| 21 | 222.285 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 6.5887E-06 | 1.1114E-09 | 7.8836E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.25 | mm | 0.309 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.78 | mm | 0.231 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 72.32 | mm | 0.289 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 289.96 | mm | 1.16 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 86.58 | mm | 0.346 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
