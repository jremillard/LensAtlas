# Zoom lens, 12 elements, 4.83 to 46.54 mm, f/1.85 to 2.29

- lens: US7515353B2/embodiment-8
- source: US7515353B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.83 to 46.54
- f_number: 1.85 to 2.29
- half_field_deg: 30 to 3.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including zoom
lens system". It has 12 elements and one aspheric surface. The focal length is 4.83 to 46.54 mm at
f/1.85 to 2.29, with a half field of 30 to 3.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.83 | 1.85 | 30 | 0.6 | 17.84 | 4.01 | 3.47 | 2.044892 |
| 2 | 11.6 | 2.02 | 12.95 | 9.19 | 9.25 | 1.97 | 5.5 | 2.050402 |
| 3 | 46.54 | 2.29 | 3.25 | 17.78 | 0.66 | 6.26 | 1.21 | 2.044621 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.217 | 1.05 | 1.84666 / 23.9 | element 1 |
| 2 | 20.995 | 4.15 | 1.60311 / 60.6 | element 2 |
| 3 | -3616.704 | 0.18 | air |  |
| 4 | 20.082 | 2.7 | 1.6968 / 55.5 | element 3 |
| 5 | 64.641 | d5 | air |  |
| 6 | 45.215 | 0.6 | 2 / 40 | element 4 |
| 7 | 6.105 | 2 | air |  |
| 8 | -17.564 | 0.65 | 1.48749 / 70.2 | element 5 |
| 9 | 15.046 | 1 | air |  |
| 10 | 11.788 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 27.758 | d11 | air |  |
| 12 | 8.873 | 2.25 | 1.6935 / 53.2 | element 7, asphere |
| 13 | 57.403 | 1.26 | air |  |
| 14 | infinity | 2.15 | air | stop |
| 15 | 24.703 | 0.65 | 1.84666 / 23.9 | element 8 |
| 16 | 8.465 | 0.6 | air |  |
| 17 | 30.758 | 1.25 | 1.6968 / 55.5 | element 9 |
| 18 | -27.998 | d18 | air |  |
| 19 | 11.714 | 2.3 | 1.7725 / 49.6 | element 10 |
| 20 | -16.115 | 0.55 | 1.80809 / 22.8 | element 11 |
| 21 | 1742.763 | d21 | air |  |
| 22 | 39.162 | 1.1 | 1.48749 / 70.2 | element 12 |
| 23 | 79.13 | 1 | air |  |
| 24 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.200416 | -1.78751E-04 | -1.60758E-06 | -7.35439E-09 | -2.91408E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.83 | mm | 0.0193 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 11.6 | mm | 0.05 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 46.54 | mm | 0.186 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- d11 of position 2 is printed as 9.52. Taken as 9.25: only then the focal length is 11.6 mm as
  printed (11.44 mm with 9.52), the image stays in place, and d5 + d11 is 18.44 mm as at the two
  other positions.
