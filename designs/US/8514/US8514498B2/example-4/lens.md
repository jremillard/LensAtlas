# Zoom lens, 10 elements, 3.6 to 43.73 mm, f/1.66 to 2.5

- lens: US8514498B2/example-4
- source: US8514498B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 43.73
- f_number: 1.66 to 2.5
- half_field_deg: 34.83 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 3.6 to 43.73 mm at
f/1.66 to 2.5, with a half field of 34.83 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 1.66 | 34.83 | 0.5 | 15.74 | 6.75 | 3.25 |
| 2 | 12 | 2.11 | 10.59 | 9.43 | 6.81 | 3.59 | 6.41 |
| 3 | 43.73 | 2.5 | 2.9 | 15.14 | 1.1 | 6.24 | 3.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.879 | 0.95 | 1.84666 / 23.9 | element 1 |
| 2 | 18.152 | 4.77 | 1.63854 / 55.4 | element 2 |
| 3 | -131.017 | 0.17 | air |  |
| 4 | 17.236 | 2.57 | 1.83481 / 42.7 | element 3 |
| 5 | 56.402 | d5 | air |  |
| 6 | 200.73 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 5.604 | 2.03 | air |  |
| 8 | -16.48 | 0.55 | 1.804 / 46.6 | element 5 |
| 9 | 9.329 | 0.82 | air |  |
| 10 | 10.868 | 1.16 | 2.10467 / 16.7 | element 6 |
| 11 | 35.008 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 7.122 | 2.99 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -53.886 | 0.13 | air | asphere |
| 15 | 7.963 | 0.55 | 1.84666 / 23.9 | element 8 |
| 16 | 5.619 | d16 | air |  |
| 17 | 12.135 | 3.31 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -6.365 | 0.5 | 1.84666 / 23.8 | element 10 |
| 19 | -10.827 | d19 | air |  |
| 20 | infinity | 1.86 | 1.51633 / 64.1 |  |
| 21 | infinity | 4.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1.6563 | 3.01286E-04 | 0 | 9.37755E-05 | 0 | -4.68275E-06 | 0 | 7.33688E-08 |
| 14 | -127.666 | -7.84933E-05 | 0 | 1.84564E-05 | 0 | -3.20728E-06 | 0 | 6.74175E-08 |
| 17 | 2.3709 | 0 | -4.25885E-04 | 0 | 3.03188E-05 | 0 | -3.5264E-06 | 0 |

| surface | A10 |
|---|---|
| 13 | 0 |
| 14 | 0 |
| 17 | 1.38179E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.54 | mm | 0.0342 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.83 deg, position 1 | 2.25 | mm | 0.045 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 43.73 | mm | 0.175 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.05 | mm | 0.0362 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
