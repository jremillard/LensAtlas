# Zoom lens, 7 elements, 4.83 to 16.5 mm, f/2.99 to 5.91

- lens: US7310191B2/embodiment-2
- source: US7310191B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.83 to 16.5
- f_number: 2.99 to 5.91
- half_field_deg: 37.88 to 12.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device and camera". It has 7 elements and 4 aspheric surfaces. The focal length is 4.83 to 16.5 mm
at f/2.99 to 5.91, with a half field of 37.88 to 12.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.83 | 2.99 | 37.875 | 16.24 | 2.7 | 4.39 |
| 2 | 8.79 | 3.96 | 22.54 | 6.86 | 7.9 | 3.93 |
| 3 | 16.5 | 5.91 | 12.335 | 1.68 | 17.3 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.238 | 1.3 | 1.878 / 38.2 | element 1 |
| 2 | 6.116 | 2.181 | air | asphere |
| 3 | 15.696 | 1.778 | 1.996 / 20.5 | element 2 |
| 4 | 62.842 | d4 | air | stop, asphere |
| 5 | infinity | 0.3 | air |  |
| 6 | 4.711 | 1.5 | 1.804 / 40.8 | element 3, asphere |
| 7 | 20.93 | 0.3 | air |  |
| 8 | 8.092 | 0.8 | 1.697 / 55.5 | element 4 |
| 9 | 52.433 | 0.4 | 1.805 / 25.5 | element 5 |
| 10 | 3.521 | 0.419 | air |  |
| 11 | 24.775 | 0.993 | 1.697 / 55.5 | element 6 |
| 12 | -24.775 | d12 | air |  |
| 13 | 33.551 | 1.438 | 1.518 / 70.3 | element 7 |
| 14 | -15.27 | d14 | air | asphere |
| 15 | infinity | 0.9 | 1.517 / 64.2 |  |
| 16 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.7285 | 1.632E-04 | -1.177E-05 | 3.548E-07 | -1.538E-09 | 0 |
| 4 | 0 | -1.619E-04 | 7.984E-06 | -2.917E-07 | 2.109E-09 | 0 |
| 6 | -0.1425 | -4.078E-04 | 1.138E-05 | -7.29E-06 | 7.546E-07 | 0 |
| 14 | 0 | 2.119E-04 | -1.102E-05 | 1.904E-07 | 1.254E-08 | -4.126E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.83 | mm | 0.0193 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.79 | mm | 0.0352 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
