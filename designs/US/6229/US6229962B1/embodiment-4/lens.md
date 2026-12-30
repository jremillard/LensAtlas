# Zoom lens, 10 elements, 5.224 to 29.02 mm, f/2.8 to 3.89

- lens: US6229962B1/embodiment-4
- source: US6229962B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.224 to 29.02
- f_number: 2.8 to 3.89
- half_field_deg: 39.2 to 7.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens and camera using the same". It
has 10 elements and 2 aspheric surfaces. The focal length is 5.224 to 29.02 mm at f/2.8 to 3.89,
with a half field of 39.2 to 7.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.224 | 2.8 | 39.2 | 1 | 34.18 | 5 | 17.723402 |
| 2 | 12.999 | 3.16 | not given | 18.08 | 14.64 | 3 | 22.180288 |
| 3 | 29.02 | 3.89 | 7.8 | 24.91 | 1 | 1 | 30.986833 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 297.91 | 3.01 | 1.80518 / 25.42 | element 1 |
| 2 | 44.453 | 9.5 | 1.60311 / 60.64 | element 2 |
| 3 | -182.657 | 0.1 | air |  |
| 4 | 41.612 | 5 | 1.834 / 37.16 | element 3 |
| 5 | 118.739 | d5 | air |  |
| 6 | 63.376 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 10.103 | 7.5 | air |  |
| 8 | -19.873 | 1.01 | 1.816 / 46.62 | element 5 |
| 9 | 17.799 | 0.3 | air |  |
| 10 | 19.395 | 4.5 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -40.342 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -11.264 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | -16.205 | d14 | air |  |
| 15 | 45.26 | 5 | 1.7725 / 49.6 | element 8 |
| 16 | -24.181 | 10.28 | air | asphere |
| 17 | 34.489 | 1 | 1.84666 / 23.78 | element 9 |
| 18 | 12.743 | 5 | 1.60311 / 60.64 | element 10 |
| 19 | -28.173 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.71324E-05 | -2.32397E-07 | 9.85797E-10 | -1.04597E-11 |
| 16 | 0 | 3.0499E-05 | 1.09847E-07 | -2.67489E-09 | 1.96027E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.224 | mm | 0.0209 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 12.999 | mm | 0.065 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 29.02 | mm | 0.15 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
