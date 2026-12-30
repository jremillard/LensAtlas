# Zoom lens, 16 elements, 6 to 105.04 mm, f/2.88 to 4.6

- lens: US7489451B2/example-2
- source: US7489451B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 105.04
- f_number: 2.88 to 4.6
- half_field_deg: 9.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking lens system and image
capturing apparatus". It has 16 elements and 5 aspheric surfaces. The focal length is 6 to 105.04 mm
at f/2.88 to 4.6, with a half field of 9.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | 9.455 | 1 | 25.891 | 3.825 | 5.879 | 0.99476 |
| 2 | 25.11 | 4 | not given | 20.17 | 6.159 | 4.667 | 14.027 | 1.001818 |
| 3 | 105.04 | 4.6 | not given | 34.48 | 1.199 | 29.891 | 1.027 | 1.002113 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.685 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 35.011 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 35.011 | 5.308 | 1.497 / 81.61 | element 3 |
| 4 | -388.072 | 0.1 | air |  |
| 5 | 30.466 | 3.32 | 1.58913 / 61.25 | element 4 |
| 6 | 56.921 | d6 | air |  |
| 7 | 42.517 | 1.1 | 1.7725 / 49.77 | element 5 |
| 8 | 7.334 | 5.18 | air |  |
| 9 | -23.235 | 0.9 | 1.62041 / 60.34 | element 6 |
| 10 | 21.058 | 0.1 | air |  |
| 11 | 15.374 | 0.9 | 1.497 / 81.61 | element 7 |
| 12 | 12.149 | 0.01 | 1.514 / 42.83 | element 8 |
| 13 | 12.149 | 2.449 | 1.84666 / 23.78 | element 9 |
| 14 | 37.074 | d14 | air |  |
| 15 | infinity | 1.885 | air | stop |
| 16 | 8.377 | 3.477 | 1.58913 / 61.25 | element 10, asphere |
| 17 | 25.473 | 0.01 | 1.514 / 42.83 | element 11 |
| 18 | 25.473 | 1.099 | 1.80518 / 25.46 | element 12 |
| 19 | 11.22 | 1.345 | air |  |
| 20 | 13.08 | 2.385 | 1.497 / 81.61 | element 13 |
| 21 | -15.864 | 2 | air |  |
| 22 | -13.119 | 0.9 | 1.53048 / 55.72 | element 14, asphere |
| 23 | -61.436 | d23 | air | asphere |
| 24 | 20.056 | 2.405 | 1.53048 / 55.72 | element 15, asphere |
| 25 | -23.047 | 0.822 | air |  |
| 26 | -36.355 | 1.2 | 1.62017 / 24.01 | element 16 |
| 27 | 168.449 | d27 | air | asphere |
| 28 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -1.0457627E-04 | -2.5718709E-06 | 8.0606108E-08 | -3.1060261E-09 | 2.5575354E-11 |
| 22 | 0 | 1.7458504E-05 | 2.770617E-06 | 1.1939172E-07 | 2.1933088E-10 | 3.6122704E-21 |
| 23 | 0 | 2.8908983E-04 | 4.0707937E-06 | 2.223822E-07 | 0 | 0 |
| 24 | 0 | -6.5876933E-05 | -2.5524857E-06 | 1.1859307E-07 | -2.4928421E-09 | 0 |
| 27 | 0 | -5.3633713E-05 | -2.6306127E-06 | 8.8272987E-08 | -1.7704644E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 25.11 | mm | 0.1 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 105.04 | mm | 0.42 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
