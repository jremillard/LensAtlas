# Zoom lens, 13 elements, 5.13 to 99.93 mm, f/2.87 to 5.82

- lens: US7990624B2/example-5
- source: US7990624B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 99.93
- f_number: 2.87 to 5.82
- half_field_deg: 37.09 to 18.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 5.13 to 99.93 mm at
f/2.87 to 5.82, with a half field of 37.09 to 18.55 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d23 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 2.87 | 37.09 | 0.7 | 26.37 | 7.79 | 4.48 | 6.5 | 1.001499 |
| 2 | 17.55 | 3.57 | 18.545 | 21.82 | 8.79 | 3.75 | 3.06 | 13.81 | 0.996825 |
| 3 | 99.93 | 5.82 | 18.545 | 41.22 | 1.95 | 1.1 | 29.25 | 4.37 | 0.990761 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.193 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 37.01 | 6.3 | 1.497 / 81.5 | element 2 |
| 3 | -702.777 | 0.2 | air |  |
| 4 | 35.961 | 4.25 | 1.60311 / 60.6 | element 3 |
| 5 | 156.906 | d5 | air |  |
| 6 | 50.721 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 10.92 | 2.1 | air |  |
| 8 | 35.606 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 9.387 | 3.6 | air |  |
| 10 | -36.86 | 0.7 | 1.8061 / 33.3 | element 6 |
| 11 | 52.442 | 0.2 | air |  |
| 12 | 18.975 | 2.4 | 1.92286 / 18.9 | element 7 |
| 13 | -151.791 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 11.623 | 3.2 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -83.577 | 4.3 | air |  |
| 17 | 25.898 | 0.8 | 1.92286 / 18.9 | element 9 |
| 18 | 10.684 | 0.5 | air |  |
| 19 | 26.374 | 2 | 1.7725 / 49.6 | element 10 |
| 20 | -33.636 | 0.4 | air |  |
| 21 | 131.126 | 0.7 | 1.60311 / 60.6 | element 11 |
| 22 | 33.819 | 0.3 | air |  |
| 23 | infinity | d23 | air |  |
| 24 | 20.173 | 2 | 1.58313 / 59.4 | element 12, asphere |
| 25 | 143.976 | d25 | air |  |
| 26 | -44.207 | 1.8 | 1.51633 / 64.1 | element 13 |
| 27 | -25.803 | 1.51 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.049432 | -9.60062E-05 | 2.70978E-07 | -6.8618E-08 | 2.12024E-09 |
| 24 | -1.85504 | 2.44173E-05 | 3.02251E-07 | -3.36277E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.17 | mm | 0.0127 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 17.55 | mm | 0.0702 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.17 | mm | 0.0127 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 99.93 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.17 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
