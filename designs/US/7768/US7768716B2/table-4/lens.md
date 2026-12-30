# Zoom lens, 4 elements, 3.2 to 8.5 mm, f/2.8 to 5.2

- lens: US7768716B2/table-4
- source: US7768716B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.2 to 8.5
- f_number: 2.8 to 5.2
- half_field_deg: 38 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic equipment
using the same". It has 4 elements and 6 aspheric surfaces. The focal length is 3.2 to 8.5 mm at
f/2.8 to 5.2, with a half field of 38 to 15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 |
|---|---|---|---|---|---|
| 1 | 3.2 | 2.8 | 38 | 3.95 | 2.01 |
| 2 | 5 | 3.6 | 25 | 2.1 | 3.35 |
| 3 | 8.5 | 5.2 | 15 | 0.78 | 5.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.323 | 0.44 | 1.497 / 81.54 | element 1, asphere |
| 2 | 4.922 | d2 | air | asphere |
| 3 | infinity | 0.27 | air | stop |
| 4 | 1.844 | 0.9 | 1.51633 / 64.14 | element 2, asphere |
| 5 | -2.442 | 0.39 | air | asphere |
| 6 | 40.886 | 0.71 | 1.60687 / 27.03 | element 3 |
| 7 | 1.55 | d7 | air | asphere |
| 8 | -15.137 | 1.1 | 1.52542 / 55.78 | element 4, asphere |
| 9 | -2.831 | 0.2 | air |  |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 3.5169 | -2.1335E-02 | 6.3053E-03 | -5.4714E-04 |
| 2 | 2.9441 | -3.089E-02 | 8.085E-03 | -7.381E-04 |
| 4 | -1.4468 | 4.3351E-03 | 1.0293E-03 | -1.9064E-03 |
| 5 | -0.1228 | 4.7204E-02 | -1.5997E-02 | 2.8091E-03 |
| 7 | -0.6647 | -3.2923E-02 | 7.3056E-02 | -2.9607E-02 |
| 8 | -2.1618 | 2.1542E-02 | -6.3161E-03 | 4.5745E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.0 deg, position 1 | 1.8 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 5 | mm | 0.051 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 8.5 | mm | 0.051 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
