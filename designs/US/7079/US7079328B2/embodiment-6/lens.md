# Zoom lens, 8 elements, 5.6 mm, f/2.8

- lens: US7079328B2/embodiment-6
- source: US7079328B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.6
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Path-bending zoom optical system". It has 8
elements and 4 aspheric surfaces. The focal length is 5.6 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.04 | 11 | 1.5091 / 56.2 | element 1, asphere |
| 2 | infinity | 0.93 | air |  |
| 3 | -6.28 | 1.1 | 1.744 / 44.8 | element 2 |
| 4 | 15.21 | 1.93 | 1.7215 / 29.2 | element 3 |
| 5 | -12.64 | 12.5077 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 6.01 | 2.52 | 1.4875 / 70.2 | element 4, asphere |
| 8 | -18.19 | 0.45 | air |  |
| 9 | 7.51 | 1.88 | 1.4875 / 70.2 | element 5 |
| 10 | -30.25 | 1.1 | 1.7552 / 27.5 | element 6 |
| 11 | 10.28 | 3 | air | asphere |
| 12 | 34.25 | 1.3 | 1.744 / 44.8 | element 7 |
| 13 | 5.41 | 3.1015 | air |  |
| 14 | 24.9 | 2.3 | 1.5481 / 45.8 | element 8 |
| 15 | -6.29 | 0.1 | air | asphere |
| 16 | infinity | 1.2 | 1.5163 / 64.1 |  |
| 17 | infinity | 1.34 | 1.5477 / 62.8 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.75 | 1.5163 / 64.1 |  |
| 20 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.7928E-04 | -1.612E-06 | 1.6422E-08 |
| 7 | 0 | -2.2255E-04 | -7.7229E-06 | -2.7706E-07 |
| 11 | 0 | 1.5404E-03 | 2.3369E-05 | 3.6073E-06 |
| 15 | 0 | 1.392E-03 | -1.8566E-05 | 4.1574E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
