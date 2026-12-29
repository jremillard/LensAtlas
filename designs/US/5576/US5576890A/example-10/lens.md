# Zoom lens, 13 elements, 36.52 to 77.42 mm, f/2.9

- lens: US5576890A/example-10
- source: US5576890A
- example: Example 10, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.52 to 77.42
- f_number: 2.9
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and one
aspheric surface. The focal length is 36.52 to 77.42 mm at f/2.9, with a half field of 31.1 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.52 | 2.9 | 31.1 | 16.43 | 37.63 | 2.64 | 18.93 | 40.924529 |
| 2 | 77.42 | 2.9 | not given | 15.33 | 0.99 | 19.64 | 1.93 | 55.936401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.33 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 38.49 | d2 | air |  |
| 3 | -79.11 | 1.8 | 1.883 / 40.8 | element 2 |
| 4 | 54.47 | 0.5 | air |  |
| 5 | 56.11 | 4.5 | 1.84666 / 23.8 | element 3 |
| 6 | 5045.3 | d6 | air |  |
| 7 | 89.26 | 1.5 | 1.84666 / 23.8 | element 4 |
| 8 | 37.81 | 8 | 1.6516 / 58.5 | element 5 |
| 9 | -103.33 | 0.15 | air |  |
| 10 | 74.97 | 4 | 1.6968 / 55.5 | element 6 |
| 11 | 1307.6 | 0.15 | air |  |
| 12 | 51.67 | 5 | 1.6968 / 55.5 | element 7 |
| 13 | 3317.12 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -93.73 | 3.3 | 1.80518 / 25.4 | element 8 |
| 16 | -31.23 | 1.3 | 1.6393 / 44.9 | element 9 |
| 17 | 77.19 | 1.4 | air |  |
| 18 | -162.57 | 1.3 | 1.60323 / 42.3 | element 10 |
| 19 | -7621.93 | d19 | air |  |
| 20 | 245.95 | 1.3 | 1.84666 / 23.8 | element 11 |
| 21 | 35.85 | 2.7 | air |  |
| 22 | 871.81 | 3 | 1.6968 / 55.5 | element 12 |
| 23 | -46.11 | 0.15 | air |  |
| 24 | 41.75 | 2.8 | 1.7725 / 49.6 | element 13 |
| 25 | 81.22 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.01734E-07 | 1.45657E-10 | 6.76429E-14 | -3.01424E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.52 | mm | 0.146 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 77.42 | mm | 0.31 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
