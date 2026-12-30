# Zoom lens, 10 elements, 5.224 mm, f/2.8

- lens: US6229962B1/embodiment-4
- source: US6229962B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.224
- f_number: 2.8
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens and camera using the same". It
has 10 elements and 2 aspheric surfaces. The focal length is 5.224 mm at f/2.8, with a half field of
39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 297.91 | 3.01 | 1.80518 / 25.42 | element 1 |
| 2 | 44.453 | 9.5 | 1.60311 / 60.64 | element 2 |
| 3 | -182.657 | 0.1 | air |  |
| 4 | 41.612 | 5 | 1.834 / 37.16 | element 3 |
| 5 | 118.739 | 1 | air |  |
| 6 | 63.376 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 10.103 | 7.5 | air |  |
| 8 | -19.873 | 1.01 | 1.816 / 46.62 | element 5 |
| 9 | 17.799 | 0.3 | air |  |
| 10 | 19.395 | 4.5 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -40.342 | 34.18 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -11.264 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | -16.205 | 5 | air |  |
| 15 | 45.26 | 5 | 1.7725 / 49.6 | element 8 |
| 16 | -24.181 | 10.28 | air | asphere |
| 17 | 34.489 | 1 | 1.84666 / 23.78 | element 9 |
| 18 | 12.743 | 5 | 1.60311 / 60.64 | element 10 |
| 19 | -28.173 | 17.723402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.71324E-05 | -2.32397E-07 | 9.85797E-10 | -1.04597E-11 |
| 16 | 0 | 3.0499E-05 | 1.09847E-07 | -2.67489E-09 | 1.96027E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.224 | mm | 0.0209 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
