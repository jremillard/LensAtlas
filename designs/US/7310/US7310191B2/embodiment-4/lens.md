# Zoom lens, 7 elements, 4.75 to 16.43 mm, f/2.78 to 5.4

- lens: US7310191B2/embodiment-4
- source: US7310191B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.43
- f_number: 2.78 to 5.4
- half_field_deg: 38.25 to 12.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device and camera". It has 7 elements and 4 aspheric surfaces. The focal length is 4.75 to 16.43 mm
at f/2.78 to 5.4, with a half field of 38.25 to 12.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.78 | 38.25 | 16.77 | 2.7 | 4.97 |
| 2 | 8.81 | 3.66 | 22.03 | 7.1 | 8.24 | 4.43 |
| 3 | 16.43 | 5.4 | 12.045 | 2.17 | 17.94 | 2.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.707 | 1.1 | 1.878 / 38.2 | element 1 |
| 2 | 5.757 | 1.219 | air | asphere |
| 3 | 9.382 | 1.778 | 1.996 / 20.5 | element 2 |
| 4 | 22.204 | d4 | air | stop, asphere |
| 5 | infinity | 0.3 | air |  |
| 6 | 4.225 | 1.5 | 1.805 / 41 | element 3, asphere |
| 7 | -50 | 0.6 | 1.717 / 29.5 | element 4 |
| 8 | 3.642 | 0.6 | air |  |
| 9 | 15.017 | 0.6 | 1.62 / 36.3 | element 5 |
| 10 | 5.586 | 1.5 | 1.589 / 61.3 | element 6 |
| 11 | -16.364 | d11 | air |  |
| 12 | 100 | 1.1 | 1.665 / 55.2 | element 7 |
| 13 | -15.52 | d13 | air | asphere |
| 14 | infinity | 0.9 | 1.517 / 64.2 |  |
| 15 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.7802 | 5.551E-05 | 1.727E-07 | -1.998E-07 | 6.955E-09 | 0 |
| 4 | 0 | -4.846E-05 | 3.42E-06 | 4.006E-08 | -4.178E-09 | 0 |
| 6 | 0 | -6.412E-04 | -4.796E-05 | 6.036E-06 | -6.47E-07 | 0 |
| 13 | 0 | 7.442E-04 | -9.347E-05 | 9.894E-06 | -5.255E-07 | 1.088E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 8.81 | mm | 0.0352 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 16.43 | mm | 0.0657 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
