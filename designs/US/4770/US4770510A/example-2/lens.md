# Zoom lens, 14 elements, 1 to 5.6 mm, f/1.2 to 1.75

- lens: US4770510A/example-2
- source: US4770510A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.6
- f_number: 1.2 to 1.75
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.6 mm at f/1.2 to 1.75, with a half field of 23.3 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.2 | 23.3 | 0.1269 | 2.088 | 0.313 | 0.582254 |
| 2 | 5.6 | 1.75 | not given | 2.067 | 0.34 | 0.121 | 0.583995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.759 | 0.129 | 1.80518 / 25.4 | element 1 |
| 2 | 3.266 | 0.688 | 1.51633 / 64.1 | element 2 |
| 3 | -13.961 | 0.016 | air |  |
| 4 | 2.894 | 0.494 | 1.60311 / 60.7 | element 3 |
| 5 | 16.367 | d5 | air |  |
| 6 | 7.739 | 0.086 | 1.6968 / 55.5 | element 4 |
| 7 | 1.253 | 0.371 | air |  |
| 8 | -1.61 | 0.086 | 1.6968 / 55.5 | element 5 |
| 9 | 1.611 | 0.311 | 1.84666 / 23.9 | element 6 |
| 10 | 15.414 | d10 | air |  |
| 11 | -2.964 | 0.086 | 1.713 / 53.8 | element 7 |
| 12 | -52.75 | d12 | air |  |
| 13 | 23.333 | 0.473 | 1.6968 / 55.5 | element 8 |
| 14 | -2.152 | 0.107 | air |  |
| 15 | infinity | 0.215 | air | stop |
| 16 | 3.64 | 0.387 | 1.65844 / 50.9 | element 9 |
| 17 | -7.611 | 0.178 | air |  |
| 18 | -2.456 | 0.107 | 1.80518 / 25.4 | element 10 |
| 19 | -10.777 | 0.016 | air |  |
| 20 | 2.975 | 0.301 | 1.60311 / 60.7 | element 11 |
| 21 | 35.225 | 1.369 | air |  |
| 22 | 4.946 | 0.086 | 1.80518 / 25.4 | element 12 |
| 23 | 1.789 | 0.132 | air |  |
| 24 | 5.75 | 0.333 | 1.51633 / 64.1 | element 13 |
| 25 | -2.308 | 0.016 | air |  |
| 26 | 2.092 | 0.311 | 1.51633 / 64.1 | element 14 |
| 27 | -12.77 | 0.43 | air |  |
| 28 | infinity | 0.591 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 5.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
