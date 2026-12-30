# Zoom lens, 13 elements, 5.12 to 97.73 mm, f/2.83 to 5.87

- lens: US7990624B2/example-2
- source: US7990624B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 97.73
- f_number: 2.83 to 5.87
- half_field_deg: 37.09 to 18.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and one aspheric surface. The focal length is 5.12 to 97.73 mm at
f/2.83 to 5.87, with a half field of 37.09 to 18.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.83 | 37.09 | 0.7 | 27.52 | 7.85 | 4.48 | 8.41 | 0.996076 |
| 2 | 14.48 | 3.52 | 18.545 | 20.73 | 12.08 | 3.81 | 4.85 | 13.6 | 1.005208 |
| 3 | 97.73 | 5.87 | 18.545 | 45.71 | 1.96 | 1.1 | 28.23 | 8.58 | 1.013144 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.433 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 41.692 | 6.25 | 1.497 / 81.5 | element 2 |
| 3 | -480.535 | 0.2 | air |  |
| 4 | 37.627 | 4.1 | 1.60311 / 60.6 | element 3 |
| 5 | 126.596 | d5 | air |  |
| 6 | 43.256 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 10.771 | 2.1 | air |  |
| 8 | 31.081 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 9.486 | 3.6 | air |  |
| 10 | -28.214 | 0.7 | 1.8061 / 33.3 | element 6 |
| 11 | 107.446 | 0.2 | air |  |
| 12 | 20.755 | 2.4 | 1.92286 / 18.9 | element 7 |
| 13 | -121.587 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.768 | 3.2 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -53.234 | 2.73 | air |  |
| 17 | 36.132 | 0.7 | 1.8061 / 33.3 | element 9 |
| 18 | 9.566 | 0.5 | air |  |
| 19 | 17.292 | 0.7 | 2.00069 / 25.5 | element 10 |
| 20 | 8.781 | 2.7 | 1.71999 / 50.2 | element 11 |
| 21 | -31.232 | 0.4 | air |  |
| 22 | -203.125 | 0.7 | 1.6968 / 55.5 | element 12 |
| 23 | 61.553 | 0.3 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | 20.699 | 1.8 | 1.58313 / 59.4 | element 13 |
| 26 | 187.324 | d26 | air |  |
| 27 | infinity | 1 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.450746 | -7.56392E-05 | 6.03037E-07 | -7.75261E-08 | 2.12024E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.07 | mm | 0.0403 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.48 | mm | 0.0579 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.26 | mm | 0.061 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 97.73 | mm | 0.391 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.24 | mm | 0.0489 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
