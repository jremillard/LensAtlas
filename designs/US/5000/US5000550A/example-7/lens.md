# Zoom lens, 13 elements, 68 to 36 mm, f/2.83

- lens: US5000550A/example-7
- source: US5000550A
- example: Example 7, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 68 to 36
- f_number: 2.83
- half_field_deg: 17.5 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 13 elements and one aspheric surface. The focal length is 68 to 36 mm at f/2.83, with
a half field of 17.5 to 31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 68 | 2.828 | 17.5 | 0.45 | 15.4 | 2.83 | 62.070131 |
| 2 | 52.13 | 2.828 | not given | 13.1 | 9.08 | 9.15 | 56.796219 |
| 3 | 36 | 2.828 | 31 | 37.85 | 2.76 | 15.47 | 51.511743 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.458 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 37.504 | 5.59 | air |  |
| 3 | 304.257 | 1.95 | 1.68893 / 31.1 | element 2 |
| 4 | 2079.191 | 8.8 | air |  |
| 5 | -829.587 | 1.8 | 1.883 / 40.8 | element 3 |
| 6 | 59.891 | 1.57 | air |  |
| 7 | 59.299 | 3.15 | 1.84666 / 23.9 | element 4 |
| 8 | 214.128 | d8 | air |  |
| 9 | 84.438 | 1.5 | 1.84666 / 23.9 | element 5 |
| 10 | 34.234 | 5.96 | 1.71299 / 53.8 | element 6 |
| 11 | -237.135 | 0.15 | air |  |
| 12 | 56.738 | 4.05 | 1.804 / 46.6 | element 7 |
| 13 | 317.349 | 0.15 | air |  |
| 14 | 58.954 | 4.09 | 1.6968 / 55.5 | element 8 |
| 15 | 452.955 | d15 | air |  |
| 16 | -141.764 | 3.69 | 1.78472 / 25.7 | element 9 |
| 17 | -34.023 | 1.19 | 1.6968 / 55.5 | element 10 |
| 18 | 54.814 | 2.67 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -63.293 | 1.72 | 1.84666 / 23.9 | element 11 |
| 21 | 55.903 | 2.15 | air |  |
| 22 | -541.018 | 2.76 | 1.6968 / 55.5 | element 12 |
| 23 | -45.263 | 0.15 | air |  |
| 24 | 97.106 | 4.47 | 1.71299 / 53.8 | element 13 |
| 25 | -56.387 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.86E-07 | -1.18E-09 | 3.16E-12 | -2.8E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68 | mm | 0.272 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 52.13 | mm | 0.209 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
