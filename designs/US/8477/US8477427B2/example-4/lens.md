# Zoom lens, 8 elements, 10 to 28 mm, f/3.44 to 5.67

- lens: US8477427B2/example-4
- source: US8477427B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 28
- f_number: 3.44 to 5.67
- half_field_deg: 42.15 to 16.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped with
zoom lens system and method for zooming zoom lens system". It has 8 elements and one aspheric
surface. The focal length is 10 to 28 mm at f/3.44 to 5.67, with a half field of 42.15 to 16.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 10 | 3.44 | 42.15 | 28.89812 | 16.6914 | 4.000002 |
| 2 | 17 | 4.29 | 26.9 | 10.91266 | 25.23855 | 4.000023 |
| 3 | 28 | 5.67 | 16.95 | 0.81878 | 38.66977 | 4.000104 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.0231 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 10.2544 | 0.12 | 1.55389 / 38.1 | element 2 |
| 3 | 7.615 | 7.8765 | air | asphere |
| 4 | 21.0175 | 2 | 1.86074 / 23.1 | element 3 |
| 5 | 41.449 | d5 | air |  |
| 6 | 24.2369 | 2.2 | 1.497 / 81.6 | element 4 |
| 7 | -52.699 | 3.027 | air |  |
| 8 | infinity | 1.2 | air | stop |
| 9 | 14.5431 | 2.5 | 1.5168 / 64.1 | element 5 |
| 10 | -17.8265 | 3.0769 | 1.7725 / 49.6 | element 6 |
| 11 | 38.5194 | 3.0769 | air |  |
| 12 | 38.5194 | 0.8 | 1.834 / 37.2 | element 7 |
| 13 | 9.2561 | 4 | 1.5168 / 64.1 | element 8 |
| 14 | -16.904 | d14 | air |  |
| 15 | infinity | 3 | 1.5168 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | -0.9625 | 2.2189E-05 | 1.4059E-05 | -2.767E-07 | 1.8788E-09 | -2.5691E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
