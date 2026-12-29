# Zoom lens, 17 elements, 28.8 to 77.49 mm, f/2.8

- lens: US5576890A/example-4
- source: US5576890A
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.49
- f_number: 2.8
- half_field_deg: 36.9 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and one
aspheric surface. The focal length is 28.8 to 77.49 mm at f/2.8, with a half field of 36.9 to 15.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.8 | 36.9 | 48.37 | 1.82 | 10.45 | 47.539755 |
| 2 | 52.29 | 2.8 | not given | 14.88 | 11.82 | 6 | 52.344378 |
| 3 | 77.49 | 2.8 | 15.6 | 2.28 | 21.82 | 1.56 | 57.142388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.226 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 38.296 | 9 | air |  |
| 3 | -461.888 | 4.5 | 1.69895 / 30.1 | element 2 |
| 4 | -96.235 | 0.12 | air |  |
| 5 | -179.098 | 1.8 | 1.7725 / 49.6 | element 3 |
| 6 | 59.711 | 1.7 | air |  |
| 7 | 39.696 | 2.9 | 1.84666 / 23.9 | element 4 |
| 8 | 48.254 | d8 | air |  |
| 9 | 61.886 | 1.5 | 1.84666 / 23.8 | element 5 |
| 10 | 36.536 | 7 | 1.713 / 53.8 | element 6 |
| 11 | -92.015 | 0.1 | air |  |
| 12 | 43.139 | 5.5 | 1.7725 / 49.6 | element 7, asphere |
| 13 | -469.393 | 1.5 | 1.84666 / 23.8 | element 8 |
| 14 | 129.333 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 805.385 | 4.1 | 1.84666 / 23.8 | element 9 |
| 17 | -23.912 | 1.1 | 1.7725 / 49.6 | element 10 |
| 18 | 56.787 | 2.8 | air |  |
| 19 | -32.304 | 1.1 | 1.83481 / 42.7 | element 11 |
| 20 | -279.112 | d20 | air |  |
| 21 | -61.974 | 1.2 | 1.84666 / 23.8 | element 12 |
| 22 | 82.543 | 3.8 | 1.713 / 53.8 | element 13 |
| 23 | -34.909 | 0.1 | air |  |
| 24 | 49.546 | 1.8 | 1.76182 / 26.5 | element 14 |
| 25 | 39.572 | 3.5 | air |  |
| 26 | -706.308 | 2.8 | 1.6968 / 55.5 | element 15 |
| 27 | -64.519 | 0.1 | air |  |
| 28 | 77.104 | 4.8 | 1.713 / 53.8 | element 16 |
| 29 | -104.361 | 1.4 | 1.84666 / 23.8 | element 17 |
| 30 | -193.661 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.67796E-07 | -1.68935E-09 | -1.43301E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 52.29 | mm | 0.209 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 77.49 | mm | 0.31 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
