# Zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.9 to 5

- lens: US6771430B2/example-5
- source: US6771430B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 21.3
- f_number: 2.9 to 5
- half_field_deg: 38.8 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 7.4 to 21.3 mm at f/2.9 to 5, with a half field of 38.8 to 15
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 7.4 | 2.9 | 38.8 | 16.4238 | 11 | 8.531 | 1.029913 |
| 2 | 13.22 | 3.8 | 23.6 | 1.2 | 11 | 16.2158 | 1.015575 |
| 3 | 21.3 | 5 | 15 | 1.2 | 3.6711 | 26.8626 | 0.987812 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3278 | 1.7 | 1.74001 / 48.16 | element 1 |
| 2 | 8.1533 | 5.75 | air | asphere |
| 3 | -174.3801 | 0.9 | 1.48749 / 70.24 | element 2 |
| 4 | 23.4928 | 2.4 | air |  |
| 5 | 17.9444 | 3.2 | 1.84666 / 23.78 | element 3 |
| 6 | 33.9654 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | infinity | 0.5 | air |  |
| 9 | 10.3019 | 2.55 | 1.66547 / 55.18 | element 4, asphere |
| 10 | -69.616 | 0.1 | air |  |
| 11 | 14.8088 | 2.55 | 1.60562 / 43.73 | element 5 |
| 12 | -14.8001 | 2 | 1.801 / 34.96 | element 6 |
| 13 | 7.8543 | 0.9 | air |  |
| 14 | 27.6364 | 0.9 | 1.801 / 34.96 | element 7 |
| 15 | 8.6622 | 2.7 | 1.61272 / 58.75 | element 8 |
| 16 | -25.3313 | d16 | air |  |
| 17 | 29.5916 | 2.3 | 1.66547 / 55.18 | element 9, asphere |
| 18 | -258.5473 | 1.922 | air |  |
| 19 | infinity | 2.76 | 1.4585 / 68 |  |
| 20 | infinity | 1.441 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.9 | 1.1806E-04 | 7.9398E-07 | -2.2635E-09 | 7.9549E-11 |
| 9 | 0 | -6.6595E-05 | -3.2353E-07 | 3.3464E-09 | -1.0176E-10 |
| 17 | 0 | -1.1657E-05 | 1.1014E-06 | -2.629E-08 | 2.7356E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.03 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.22 | mm | 0.0529 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0157 | mm | 0.00661 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 21.3 | mm | 0.0852 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.988 | mm | 0.0106 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
