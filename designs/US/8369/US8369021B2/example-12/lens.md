# Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.21 to 5.58

- lens: US8369021B2/example-12
- source: US8369021B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 29.3
- f_number: 3.21 to 5.58
- half_field_deg: 41.4 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped
therewith, and method for zooming zoom lens system". It has 8 elements and 2 aspheric surfaces. The
focal length is 10.25 to 29.3 mm at f/3.21 to 5.58, with a half field of 41.4 to 16.2 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 10.25 | 3.21 | 41.4 | 20.94442 | 13.7311 | 0.499899 |
| 2 | 17.3 | 4.06 | 26.5 | 8.43913 | 21.40412 | 0.499898 |
| 3 | 29.3 | 5.58 | 16.2 | 0.9928 | 34.46456 | 0.499979 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.439 | 1 | 1.76802 / 49.2 | element 1 |
| 2 | 8.118 | 5.99 | air | asphere |
| 3 | 100 | 1 | 1.603 / 65.4 | element 2 |
| 4 | 26.8669 | 1.3691 | air |  |
| 5 | 17.5015 | 2.0628 | 1.84666 / 23.8 | element 3 |
| 6 | 34.8099 | d6 | air |  |
| 7 | 16.4422 | 1.6 | 1.497 / 81.6 | element 4 |
| 8 | -155.682 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 13.4155 | 2.5 | 1.757 / 47.8 | element 5 |
| 11 | -32.3998 | 2.3647 | 1.90366 / 31.3 | element 6 |
| 12 | 18.3396 | 4.2568 | air |  |
| 13 | 28.2532 | 4.5 | 1.54771 / 62.9 | element 7 |
| 14 | -10.4654 | 1 | 1.883 / 40.8 | element 8 |
| 15 | -33.0184 | d15 | air | asphere |
| 16 | infinity | 3.54 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6062 | 3.4731E-05 | 5.7359E-07 | -4.0968E-09 | 3.5914E-11 |
| 15 | -75.9205 | -1.527E-04 | 7.9423E-06 | -1.1109E-07 | 5.5659E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 29.3 | mm | 0.117 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
