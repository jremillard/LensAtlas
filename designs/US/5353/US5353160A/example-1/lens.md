# Zoom lens, 5 elements, 28 to 56 mm, f/4.6 to 7.49

- lens: US5353160A/example-1
- source: US5353160A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 56
- f_number: 4.6 to 7.49
- half_field_deg: 37.7 to 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 5 elements and 2 aspheric surfaces. The focal length is 28 to 56 mm at f/4.6 to 7.49, with a
half field of 37.7 to 21.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 28 | 4.6 | 37.7 | 2.757 | 10.363 | 7.598302 |
| 2 | 39.6 | 5.84 | 28.6 | 7.569 | 5.551 | 17.644018 |
| 3 | 56 | 7.49 | 21.1 | 11.468 | 1.652 | 31.327443 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.095 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 10.859 | 0.8 | air |  |
| 3 | 10.794 | 4.26 | 1.48749 / 70.2 | element 2 |
| 4 | 25.604 | d4 | air |  |
| 5 | infinity | 1.8 | air | stop |
| 6 | -6.509 | 1 | 1.80518 / 25.43 | element 3 |
| 7 | -7.653 | 1.47 | air |  |
| 8 | -447.632 | 3.14 | 1.60311 / 60.7 | element 4 |
| 9 | -11.56 | d9 | air | asphere |
| 10 | -13.548 | 1.71 | 1.5231 / 50.84 | element 5, asphere |
| 11 | 194.729 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 9.4515E-05 | 8.4363E-08 | 9.0888E-09 | 1.3164E-10 |
| 10 | 0 | 8.0318E-05 | 2.1879E-07 | 2.1621E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 39.6 | mm | 0.158 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.64 | mm | 0.0706 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.33 | mm | 0.125 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
