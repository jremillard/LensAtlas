# Zoom lens, 17 elements, 28.8 to 77.4 mm, f/2.8

- lens: US5576890A/example-7
- source: US5576890A
- example: Example 7, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.4
- f_number: 2.8
- half_field_deg: 36.9 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and 2 aspheric
surfaces. The focal length is 28.8 to 77.4 mm at f/2.8, with a half field of 36.9 to 15.6 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d19 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.8 | 36.9 | 44.55 | 1.78 | 10.59 | 50.270166 |
| 2 | 51.81 | 2.8 | not given | 13.81 | 11.78 | 6.14 | 55.07642 |
| 3 | 77.4 | 2.8 | 15.6 | 1.79 | 21.78 | 1.7 | 59.886358 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.318 | 2.2 | 1.83481 / 42.7 | element 1, asphere |
| 2 | 43.56 | 16 | air |  |
| 3 | -1512.328 | 2 | 1.83481 / 42.7 | element 2 |
| 4 | 35.617 | 5 | 1.84666 / 23.8 | element 3 |
| 5 | 88.28 | 1.5 | air |  |
| 6 | 53.563 | 2.5 | 1.84666 / 23.8 | element 4 |
| 7 | 60.304 | d7 | air |  |
| 8 | 79.55 | 1.5 | 1.84666 / 23.8 | element 5 |
| 9 | 39.269 | 7.5 | 1.713 / 53.8 | element 6 |
| 10 | -88.346 | 0.1 | air |  |
| 11 | 41.335 | 7 | 1.7725 / 49.6 | element 7 |
| 12 | -147.232 | 1.5 | 1.84666 / 23.8 | element 8 |
| 13 | 188.635 | d13 | air | asphere |
| 14 | infinity | 1 | air | stop |
| 15 | 662.981 | 4.1 | 1.84666 / 23.8 | element 9 |
| 16 | -26.757 | 1.1 | 1.7725 / 49.6 | element 10 |
| 17 | 55.441 | 2.8 | air |  |
| 18 | -33.069 | 1.1 | 1.83481 / 42.7 | element 11 |
| 19 | -7905.451 | d19 | air |  |
| 20 | -83.147 | 1.2 | 1.84666 / 23.8 | element 12 |
| 21 | 883.745 | 3.5 | 1.713 / 53.8 | element 13 |
| 22 | -36.241 | 0.1 | air |  |
| 23 | 45.804 | 1.8 | 1.76182 / 26.5 | element 14 |
| 24 | 37.229 | 3.5 | air |  |
| 25 | -182.28 | 2.5 | 1.6968 / 55.5 | element 15 |
| 26 | -57.812 | 0.1 | air |  |
| 27 | 87.431 | 5 | 1.713 / 53.8 | element 16 |
| 28 | -56.322 | 1.4 | 1.84666 / 23.8 | element 17 |
| 29 | -149.333 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.78991E-07 | -4.6221E-11 | 1.60066E-14 |
| 13 | 0 | 3.56175E-07 | -1.61754E-11 | 1.481666E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 51.81 | mm | 0.207 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 77.4 | mm | 0.31 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
