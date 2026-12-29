# Zoom lens, 4 elements, 39.3 to 77.6 mm, f/3.6 to 7.1

- lens: US5327290A/example-40
- source: US5327290A
- example: Example 40, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 77.6
- f_number: 3.6 to 7.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 39.3 to 77.6 mm at f/3.6 to 7.1. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 10.754 | 11.930694 |
| 2 | 59.3 | 5.4 | not given | 4.921 | 31.570906 |
| 3 | 77.6 | 7.1 | not given | 2.196 | 49.667139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.47 | 4 | 1.84666 / 23.82 | element 1, asphere |
| 2 | 11.545 | 4.333 | air |  |
| 3 | 39.577 | 4.52 | 1.5168 / 64.2 | element 2, asphere |
| 4 | -11.521 | d4 | air |  |
| 5 | -23.871 | 3.142 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -18.796 | 5.928 | air |  |
| 7 | -11.123 | 1.044 | 1.7425 / 52.47 | element 4, asphere |
| 8 | -38.151 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.08607 | -7.8212E-05 | -5.4025E-07 | -1.195E-08 | 2.0314E-10 | -3.8096E-12 |
| 3 | 0.0057 | 3.0998E-05 | 3.3398E-07 | 9.4506E-10 | -5.9906E-11 | 2.0875E-14 |
| 5 | -0.01407 | 4.7405E-05 | -2.9894E-07 | 6.4291E-09 | -5.9906E-11 | 2.0875E-14 |
| 7 | -0.21727 | -1.8788E-05 | -3.1898E-07 | 1.6678E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 40 in text.md |
| f_2 | focal length | position 2 | 59.3 | mm | 0.237 | printed | lens table of Example 40 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 40 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
