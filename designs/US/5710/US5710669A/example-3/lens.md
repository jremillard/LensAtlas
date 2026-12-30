# Zoom lens, 15 elements, 18.54 to 34.09 mm, f/2.9

- lens: US5710669A/example-3
- source: US5710669A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 34.09
- f_number: 2.9
- half_field_deg: 49.4 to 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle zoom lens". It has 15 elements and
2 aspheric surfaces. The focal length is 18.54 to 34.09 mm at f/2.9, with a half field of 49.4 to
32.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 2.9 | 49.4 | 17.17 | 0.97 | 8.09 | 38.486279 |
| 2 | 27.94 | 2.9 | not given | 4.95 | 5.65 | 3.41 | 48.061066 |
| 3 | 34.09 | 2.9 | 32.4 | 1.03 | 8.15 | 0.91 | 54.594232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.61 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 19.5 | 14.21 | air |  |
| 3 | -49.03 | 2.2 | 1.7859 / 44.2 | element 2 |
| 4 | -51.7 | 5.27 | air |  |
| 5 | -42.65 | 1.2 | 1.83481 / 42.7 | element 3 |
| 6 | -10141.3 | 2.26 | 1.84666 / 23.9 | element 4 |
| 7 | -78.23 | d7 | air |  |
| 8 | 113.2 | 1.1 | 1.84666 / 23.8 | element 5 |
| 9 | 30.25 | 4.6 | 1.48749 / 70.2 | element 6 |
| 10 | -59.58 | 0.15 | air |  |
| 11 | 34.66 | 4.35 | 1.62004 / 36.3 | element 7 |
| 12 | -77.21 | d12 | air |  |
| 13 | infinity | 3.08 | air | stop |
| 14 | -46.81 | 1.29 | 1.883 / 40.8 | element 8 |
| 15 | 373.45 | 1.63 | air |  |
| 16 | -46.63 | 1.28 | 1.713 / 53.8 | element 9 |
| 17 | 29.87 | 4.35 | 1.84666 / 23.9 | element 10 |
| 18 | -111.1 | d18 | air |  |
| 19 | 30.51 | 6.68 | 1.6968 / 55.5 | element 11 |
| 20 | -35.74 | 1 | 1.76182 / 26.5 | element 12 |
| 21 | -116.4 | 0.2 | air |  |
| 22 | 31.43 | 1.31 | 1.80518 / 25.4 | element 13 |
| 23 | 21.79 | 2.97 | air |  |
| 24 | 81.54 | 8.84 | 1.60311 / 60.7 | element 14 |
| 25 | -19.64 | 1.6 | 1.80518 / 25.4 | element 15 |
| 26 | -54.29 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.065E-06 | -4.514E-10 | -1.415E-12 | 6.497E-15 |
| 26 | 0 | 9.732E-06 | 1.503E-08 | 1.014E-11 | 1.813E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 27.94 | mm | 0.112 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 34.09 | mm | 0.136 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
