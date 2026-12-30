# Zoom lens, 9 elements, 6.6 to 31.85 mm, f/2.78 to 5.45

- lens: US7764439B2/example-4
- source: US7764439B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.6 to 31.85
- f_number: 2.78 to 5.45
- half_field_deg: 32.53 to 6.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 7 aspheric surfaces. The focal length is 6.6 to 31.85 mm at
f/2.78 to 5.45, with a half field of 32.53 to 6.58 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 2.78 | 32.53 | 1.08 | 10.5 | 2.8 | 1.46 |
| 2 | 10.2 | 3.17 | 20.015 | 4.28 | 6.85 | 3.84 | 2 |
| 3 | 16.4 | 3.7 | 12.62 | 7.25 | 3.38 | 4.94 | 3.24 |
| 4 | 22.69 | 4.35 | 9.19 | 8.78 | 1.94 | 8.01 | 2.59 |
| 5 | 31.85 | 5.45 | 6.575 | 9.51 | 0.7 | 12.64 | 1.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.105 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 13.55 | 3.4 | 1.497 / 81.54 | element 2 |
| 3 | -65.008 | d3 | air |  |
| 4 | -13.94 | 1 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 5.016 | 1.25 | air | asphere |
| 6 | 8.993 | 1.8 | 1.92286 / 20.88 | element 4 |
| 7 | 33.594 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 3.837 | 2.64 | 1.497 / 81.54 | element 5, asphere |
| 10 | 197.151 | 0.5 | 1.6727 / 32.1 | element 6 |
| 11 | 5.421 | 1.5 | 1.58913 / 61.14 | element 7 |
| 12 | -8.056 | 1.75 | air | asphere |
| 13 | -45.923 | 1 | 1.6935 / 53.21 | element 8, asphere |
| 14 | 4.948 | d14 | air | asphere |
| 15 | 10.719 | 1.8 | 1.48749 / 70.41 | element 9 |
| 16 | -65.649 | d16 | air | asphere |
| 17 | infinity | 0.53 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.734 | 3.81503E-05 | 1.13065E-05 | -4.06931E-07 | 5.57665E-09 |
| 5 | 0 | -8.22923E-04 | -1.09424E-05 | 2.08584E-07 | -5.80955E-08 |
| 9 | 0 | -1.0411E-03 | -8.07966E-07 | -4.43569E-06 | 8.64254E-08 |
| 12 | 0 | 4.69718E-03 | -8.50261E-06 | -1.73554E-05 | 4.19191E-06 |
| 13 | -2317.509 | -1.85235E-04 | -9.09826E-05 | -2.32982E-04 | 2.8628E-05 |
| 14 | 0 | 5.23559E-04 | -7.73655E-04 | -1.30728E-05 | 9.3815E-06 |
| 16 | 0 | -3.35014E-04 | 4.7416E-06 | 4.18422E-07 | -1.57103E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.2 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.4 | mm | 0.0656 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 22.69 | mm | 0.0908 | printed | lens table of Example 4 in text.md |
| f_5 | focal length | position 5 | 31.85 | mm | 0.127 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
