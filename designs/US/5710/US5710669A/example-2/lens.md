# Zoom lens, 14 elements, 18.54 to 34.09 mm, f/2.9

- lens: US5710669A/example-2
- source: US5710669A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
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

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle zoom lens". It has 14 elements and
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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 2.9 | 49.4 | 16.97 | 0.89 | 9.65 | 38.454417 |
| 2 | 28.01 | 2.9 | not given | 4.86 | 6.73 | 3.82 | 47.874611 |
| 3 | 34.09 | 2.9 | 32.4 | 1.05 | 9.64 | 0.91 | 54.290387 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.477 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 19.318 | 16.34 | air |  |
| 3 | -56.001 | 1.6 | 1.804 / 46.6 | element 2 |
| 4 | 114.64 | 3.12 | air |  |
| 5 | 138.086 | 2.4 | 1.84666 / 23.9 | element 3 |
| 6 | -182.979 | d6 | air |  |
| 7 | 126.45 | 1.2 | 1.84666 / 23.9 | element 4 |
| 8 | 27.627 | 4.49 | 1.48749 / 70.2 | element 5 |
| 9 | -83.229 | 0.15 | air |  |
| 10 | 34.45 | 4.45 | 1.6398 / 34.5 | element 6 |
| 11 | -78.015 | d11 | air |  |
| 12 | infinity | 2.91 | air | stop |
| 13 | -51.628 | 2.04 | 1.883 / 40.8 | element 7 |
| 14 | -2050.673 | 1.49 | air |  |
| 15 | -46.631 | 1.42 | 1.72916 / 54.7 | element 8 |
| 16 | 39.508 | 3.58 | 1.84666 / 23.9 | element 9 |
| 17 | -113.167 | d17 | air |  |
| 18 | 29.737 | 6.88 | 1.6968 / 55.5 | element 10 |
| 19 | -41.111 | 1 | 1.7185 / 33.5 | element 11 |
| 20 | -162.08 | 0.15 | air |  |
| 21 | 29.823 | 1.31 | 1.80518 / 25.4 | element 12 |
| 22 | 21.504 | 3.27 | air |  |
| 23 | 80.12 | 9.21 | 1.618 / 63.4 | element 13 |
| 24 | -19.327 | 1.6 | 1.80518 / 25.4 | element 14 |
| 25 | -60.421 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.332965E-06 | 1.547466E-09 | -4.27366E-12 | 1.013502E-14 |
| 25 | 0 | 9.911284E-06 | 1.760862E-08 | -1.216068E-11 | 2.611625E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 28.01 | mm | 0.112 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 34.09 | mm | 0.136 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
