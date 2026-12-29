# Zoom lens, 6 elements, 29 to 55 mm, f/4.6 to 8.7

- lens: US5610767A/example-4
- source: US5610767A
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 55
- f_number: 4.6 to 8.7
- half_field_deg: 36.1 to 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system with small
numbers of lenses and wide viewing angle". It has 6 elements and 2 aspheric surfaces. The focal
length is 29 to 55 mm at f/4.6 to 8.7, with a half field of 36.1 to 21.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 29 | 4.6 | 36.1 | 6.68 | 10.95014 |
| 2 | 35 | 5.6 | 31.4 | 5.18 | 16.457368 |
| 3 | 55 | 8.7 | 21.5 | 2.54 | 34.854373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.878 | 1.54 | 1.834 / 37.2 | element 1 |
| 2 | -56.851 | 0.8 | air |  |
| 3 | 434 | 2.57 | 1.58547 / 29.9 | element 2, asphere |
| 4 | -71.97 | 0.32 | air |  |
| 5 | 27.147 | 4.39 | 1.60311 / 60.7 | element 3 |
| 6 | -5.577 | 2.3 | 1.834 / 37.2 | element 4 |
| 7 | -9.6 | d7 | air |  |
| 8 | -66.38 | 3 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -23.487 | 3.46 | air |  |
| 10 | -7.3 | 1.4 | 1.7725 / 49.6 | element 6 |
| 11 | -40.691 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.8033504E-04 | 9.2166874E-07 | -2.9938957E-08 |
| 8 | 0 | 1.6051417E-04 | 1.0599391E-06 | 2.7218433E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.95 | mm | 0.0438 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.46 | mm | 0.0658 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 55 | mm | 0.22 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.82 | mm | 0.139 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
