# Zoom lens, 6 elements, 6.81 to 19.82 mm, f/2.85 to 5.37

- lens: US7471459B2/example-3
- source: US7471459B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.81 to 19.82
- f_number: 2.85 to 5.37
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 5 aspheric surfaces. The focal length is 6.81 to 19.82 mm at
f/2.85 to 5.37. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.81 | 2.85 | not given | 10.21 | 5.91 | 1.41 |
| 2 | 11.619 | 3.78 | not given | 4.2 | 5.95 | 4.34 |
| 3 | 19.82 | 5.37 | not given | 0.66 | 6.02 | 9.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14898.846 | 1 | 1.883 / 40.76 | element 1 |
| 2 | 6.423 | 2.11 | air | asphere |
| 3 | 10.315 | 1.3 | 1.92286 / 20.88 | element 2 |
| 4 | 20.902 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.307 | 3.06 | 1.497 / 81.54 | element 3, asphere |
| 7 | -7.02 | 0.5 | 1.6727 / 32.1 | element 4 |
| 8 | -100 | 1.27 | 1.58913 / 61.14 | element 5 |
| 9 | -15.9 | d9 | air | asphere |
| 10 | -20.236 | 1 | 1.6935 / 53.21 | element 6, asphere |
| 11 | 20 | d11 | air | asphere |
| 12 | infinity | 0.91 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.28 | air |  |
| 14 | infinity | 0.53 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.21409E-04 | 1.77359E-06 | -8.59542E-07 | 2.17513E-08 |
| 6 | 0 | -5.81631E-04 | 7.05939E-06 | 7.1818E-07 | 7.05689E-08 |
| 9 | 0 | 1.51118E-03 | 1.78503E-04 | -1.9685E-05 | 2.82432E-06 |
| 10 | -309.655 | -1.11996E-02 | 1.06613E-03 | -1.64863E-04 | 1.16951E-05 |
| 11 | 0 | -5.95012E-03 | 2.46173E-04 | -1.14677E-05 | 1.07814E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.81 | mm | 0.0272 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.619 | mm | 0.0465 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.82 | mm | 0.0793 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
