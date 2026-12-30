# Zoom lens, 17 elements, 28.8 to 77.46 mm, f/2.8

- lens: US5576890A/example-8
- source: US5576890A
- example: Example 8, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.46
- f_number: 2.8
- half_field_deg: 36.9 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and 2 aspheric
surfaces. The focal length is 28.8 to 77.46 mm at f/2.8, with a half field of 36.9 to 15.6 degrees.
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
| 1 | 28.8 | 2.8 | 36.9 | 42.41 | 1.78 | 10.68 | 50.01058 |
| 2 | 51.51 | 2.8 | not given | 13.39 | 11.78 | 6.23 | 54.825385 |
| 3 | 77.46 | 2.8 | 15.6 | 1.74 | 21.78 | 1.79 | 59.639745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.223 | 2.2 | 1.83481 / 42.7 | element 1, asphere |
| 2 | 37.278 | 16 | air |  |
| 3 | -1600.958 | 2 | 1.83481 / 42.7 | element 2 |
| 4 | 32.493 | 5.5 | 1.84666 / 23.8 | element 3 |
| 5 | 71.677 | 1.5 | air |  |
| 6 | 50.112 | 3 | 1.84666 / 23.8 | element 4 |
| 7 | 61.032 | d7 | air |  |
| 8 | 74.083 | 1.5 | 1.84666 / 23.8 | element 5 |
| 9 | 32.486 | 7.5 | 1.713 / 53.8 | element 6 |
| 10 | -289.769 | 0.1 | air |  |
| 11 | 76.844 | 5.5 | 1.7725 / 49.6 | element 7 |
| 12 | -151.673 | 1.4 | 1.84666 / 23.8 | element 8 |
| 13 | 340.344 | 0.1 | air |  |
| 14 | 54.698 | 4.5 | 1.7725 / 49.6 | element 9 |
| 15 | 1076.398 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 179.919 | 4.1 | 1.84666 / 23.8 | element 10 |
| 18 | -29.32 | 1.1 | 1.7725 / 49.6 | element 11 |
| 19 | 55.441 | 2.9 | air |  |
| 20 | -32.601 | 1.1 | 1.83481 / 42.7 | element 12 |
| 21 | 199.184 | d21 | air |  |
| 22 | -146.326 | 1.4 | 1.84666 / 23.8 | element 13 |
| 23 | -238.52 | 3.8 | 1.713 / 53.8 | element 14 |
| 24 | -31.546 | 0.1 | air |  |
| 25 | -92.279 | 2.8 | 1.6968 / 55.5 | element 15 |
| 26 | -56.757 | 0.1 | air |  |
| 27 | 125.405 | 5 | 1.713 / 53.8 | element 16, asphere |
| 28 | -38.566 | 1.4 | 1.84666 / 23.8 | element 17 |
| 29 | -373.726 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.78122E-07 | 2.31162E-10 | -7.07093E-14 |
| 27 | 0 | -1.9333E-06 | -4.86862E-09 | 3.0832E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 51.51 | mm | 0.206 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 77.46 | mm | 0.31 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
