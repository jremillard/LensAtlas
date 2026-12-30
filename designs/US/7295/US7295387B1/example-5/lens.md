# Zoom lens, 10 elements, 4.8 to 23 mm, f/2.4 to 4.1

- lens: US7295387B1/example-5
- source: US7295387B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23
- f_number: 2.4 to 4.1
- half_field_deg: 32.6 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Lens optical system". It has 10 elements and 4
aspheric surfaces. The focal length is 4.8 to 23 mm at f/2.4 to 4.1, with a half field of 32.6 to
7.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.4 | 32.6 | 23.5 | 0.8 | 0.3 | 11.9 |
| 2 | 10.5 | 3.25 | 16.4 | 8.1 | 4.6 | 5.6 | 6.9 |
| 3 | 23 | 4.1 | 7.7 | 0.9 | 18 | 12 | 0.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.33 | 0.63 | 1.773 / 49.6 | element 1, asphere |
| 2 | 11.94 | 1.9 | air |  |
| 3 | 42.15 | 1.28 | 1.805 / 25.4 | element 2, asphere |
| 4 | 142.47 | d4 | air |  |
| 5 | 37.08 | 0.42 | 1.847 / 23.8 | element 3 |
| 6 | 15.49 | 3 | 1.734 / 51.5 | element 4 |
| 7 | -93.8 | 0.35 | air |  |
| 8 | 20.15 | 1.68 | 1.72 / 50.2 | element 5 |
| 9 | -71.59 | d9 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | -11.17 | 1.19 | 1.805 / 25.4 | element 6 |
| 12 | -7.44 | 0.42 | 1.487 / 70.2 | element 7 |
| 13 | 22.81 | d13 | air |  |
| 14 | 21.27 | 1.73 | 1.773 / 49.6 | element 8, asphere |
| 15 | -19.74 | 0.1 | air |  |
| 16 | -625.34 | 0.42 | 1.847 / 23.8 | element 9 |
| 17 | 8.07 | 6 | 1.773 / 49.6 | element 10 |
| 18 | -35.23 | 5.21 | air |  |
| 19 | infinity | 3.4 | 1.517 / 64.1 |  |
| 20 | infinity | 1.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.46E-05 | -6.68E-07 | 3.09E-09 |
| 3 | 0 | 2.19E-05 | 1E-06 | -7.81E-10 |
| 9 | 0 | 2.77E-05 | 2.05E-08 | -1.74E-09 |
| 14 | 0 | -1.32E-04 | 2.26E-07 | -1.35E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23 | mm | 0.092 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
