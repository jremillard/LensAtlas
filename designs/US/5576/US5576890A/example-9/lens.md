# Zoom lens, 17 elements, 28.8 to 77.35 mm, f/2.8

- lens: US5576890A/example-9
- source: US5576890A
- example: Example 9, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.35
- f_number: 2.8
- half_field_deg: 36.9 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and 2 aspheric
surfaces. The focal length is 28.8 to 77.35 mm at f/2.8, with a half field of 36.9 to 15.6 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.8 | 36.9 | 42.81 | 1.95 | 11.11 | 47.633587 |
| 2 | 51.47 | 2.8 | not given | 13.44 | 10.8 | 6.26 | 52.485683 |
| 3 | 77.35 | 2.8 | 15.6 | 1.65 | 19.65 | 1.41 | 57.336402 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.212 | 2.2 | 1.83481 / 42.7 | element 1, asphere |
| 2 | 40.145 | 16 | air |  |
| 3 | -734.079 | 2 | 1.83481 / 42.7 | element 2 |
| 4 | 32.424 | 5.5 | 1.84666 / 23.8 | element 3 |
| 5 | 65.788 | 1.5 | air |  |
| 6 | 49.287 | 3 | 1.84666 / 23.8 | element 4 |
| 7 | 61.693 | d7 | air |  |
| 8 | 77.96 | 1.5 | 1.84666 / 23.8 | element 5 |
| 9 | 31.802 | 7.5 | 1.713 / 53.8 | element 6 |
| 10 | -198.781 | 0.1 | air |  |
| 11 | 77.219 | 5.5 | 1.7725 / 49.6 | element 7 |
| 12 | -168.989 | 1.4 | 1.84666 / 23.8 | element 8 |
| 13 | 357.536 | 0.1 | air |  |
| 14 | 50.032 | 4.5 | 1.7725 / 49.6 | element 9 |
| 15 | 1036.923 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 159.183 | 4.1 | 1.84666 / 23.8 | element 10 |
| 18 | -28.287 | 1.1 | 1.7725 / 49.6 | element 11 |
| 19 | 53.088 | 2.9 | air |  |
| 20 | -34.394 | 1.1 | 1.83481 / 42.7 | element 12 |
| 21 | 122.601 | d21 | air |  |
| 22 | -152.863 | 1.4 | 1.84666 / 23.8 | element 13 |
| 23 | -275.361 | 3.8 | 1.713 / 53.8 | element 14 |
| 24 | -31.874 | 0.1 | air |  |
| 25 | -92.992 | 2.8 | 1.6968 / 55.5 | element 15 |
| 26 | -57.447 | 0.1 | air |  |
| 27 | 126.107 | 5 | 1.713 / 53.8 | element 16 |
| 28 | -38.422 | 1.4 | 1.84666 / 23.8 | element 17 |
| 29 | -550.494 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.90348E-07 | 2.99605E-10 | -1.28883E-13 |
| 29 | 0 | 1.86774E-06 | 6.79916E-09 | -7.60901E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 51.47 | mm | 0.206 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 77.35 | mm | 0.309 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
