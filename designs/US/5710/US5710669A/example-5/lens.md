# Zoom lens, 15 elements, 18.54 to 34.03 mm, f/2.9

- lens: US5710669A/example-5
- source: US5710669A
- example: Example 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 34.03
- f_number: 2.9
- half_field_deg: 49.4 to 32.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle zoom lens". It has 15 elements and
2 aspheric surfaces. The focal length is 18.54 to 34.03 mm at f/2.9, with a half field of 49.4 to
32.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d18 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 2.9 | 49.4 | 17.39 | 0.67 | 6.98 | 38.493066 |
| 2 | 27.94 | 2.9 | not given | 5.02 | 4.69 | 2.96 | 48.120821 |
| 3 | 34.03 | 2.9 | 32.45 | 1.02 | 6.74 | 0.91 | 54.674866 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.14 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 19.62 | 14.46 | air |  |
| 3 | -45.24 | 2.1 | 1.7859 / 44.2 | element 2 |
| 4 | -47.05 | 5.33 | air |  |
| 5 | -43.61 | 1.2 | 1.83481 / 42.7 | element 3 |
| 6 | 94.27 | 3.02 | 1.84666 / 23.9 | element 4 |
| 7 | -83.2 | d7 | air |  |
| 8 | 80.78 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | 26.44 | 4.65 | 1.48749 / 70.2 | element 6 |
| 10 | -67.68 | 0.15 | air |  |
| 11 | 32.55 | 4.45 | 1.58267 / 46.4 | element 7 |
| 12 | -65.39 | d12 | air |  |
| 13 | infinity | 2.35 | air | stop |
| 14 | -109.74 | 1.34 | 1.883 / 40.8 | element 8 |
| 15 | 133.12 | 2.46 | air |  |
| 16 | -30.16 | 1.25 | 1.6968 / 55.5 | element 9 |
| 17 | 31.92 | 4.49 | 1.84666 / 23.9 | element 10 |
| 18 | -143.09 | d18 | air |  |
| 19 | 32.22 | 8.1 | 1.72916 / 54.7 | element 11 |
| 20 | -34.94 | 0.34 | air |  |
| 21 | -34.53 | 1.2 | 1.834 / 37.2 | element 12 |
| 22 | -100.14 | 0.2 | air |  |
| 23 | 29.45 | 1.3 | 1.84666 / 23.8 | element 13 |
| 24 | 21.44 | 2.76 | air |  |
| 25 | 82.37 | 7.73 | 1.6485 / 53 | element 14 |
| 26 | -17.44 | 1.6 | 1.80518 / 25.4 | element 15 |
| 27 | -59.011 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.324E-06 | -3.105E-09 | 6.459E-12 | -5.426E-15 | 6.147E-18 | 0 |
| 27 | 0 | 1.031E-05 | -2.779E-08 | 8.238E-10 | -7.967E-12 | 3.954E-14 | -7.441E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 27.94 | mm | 0.112 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 34.03 | mm | 0.136 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
