# Zoom lens, 16 elements, 15.292 to 26.748 mm, f/3.2

- lens: US7359125B2/example-3
- source: US7359125B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.292 to 26.748
- f_number: 3.2
- half_field_deg: 55.7 to 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Two-lens-group zoom lens system". It has 16
elements and 3 aspheric surfaces. The focal length is 15.292 to 26.748 mm at f/3.2, with a half
field of 55.7 to 38.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d29 |
|---|---|---|---|---|---|
| 1 | 15.292 | 3.2 | 55.7 | 33.782 | 37.003926 |
| 2 | 19.88 | 3.2 | not given | 17.223 | 45.15065 |
| 3 | 26.748 | 3.2 | 38.8 | 3.052 | 57.345727 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.7169 | 3.5 | 1.804 / 46.58 | element 1 |
| 2 | 33.5072 | 10.3 | air |  |
| 3 | 43.3838 | 4 | 1.6943 / 53.37 | element 2 |
| 4 | 17.2282 | 10.6 | air | asphere |
| 5 | 50.5012 | 2.5 | 1.741 / 52.67 | element 3 |
| 6 | 28.4514 | 0.3 | 1.55389 / 38.09 | element 4 |
| 7 | 33.2605 | 11.95 | air | asphere |
| 8 | -65.8568 | 1 | 1.49782 / 82.56 | element 5 |
| 9 | 39.9794 | 2 | air |  |
| 10 | 43.1281 | 6.3 | 1.8044 / 39.57 | element 6 |
| 11 | -233.3709 | d11 | air |  |
| 12 | 30.4383 | 2.7 | 1.5168 / 64.1 | element 7 |
| 13 | 61.5695 | 6.792 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 37.242 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 19.5075 | 6.5782 | 1.62374 / 47.04 | element 9 |
| 17 | -119.8537 | 6.5 | air |  |
| 18 | -30.8199 | 1.8581 | 1.83481 / 42.72 | element 10 |
| 19 | 130.1137 | 0.1 | air |  |
| 20 | 28.7604 | 5.2883 | 1.65844 / 50.88 | element 11 |
| 21 | -109.0732 | 0.9141 | air |  |
| 22 | 69.3767 | 1.333 | 1.7725 / 49.61 | element 12 |
| 23 | 17.4517 | 8.407 | 1.49782 / 82.56 | element 13 |
| 24 | -45.5775 | 1 | air |  |
| 25 | 155.7609 | 7.5 | 1.49782 / 82.56 | element 14 |
| 26 | -17.9304 | 1 | 1.7859 / 44.2 | element 15 |
| 27 | -328.5906 | 1.6218 | air |  |
| 28 | 9050.9522 | 3.3019 | 1.58913 / 61.18 | element 16 |
| 29 | -47.9982 | d29 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.6945 | -8.6964E-06 | -6.0609E-09 | -4.5765E-12 | -1.9302E-15 |
| 7 | -1.2488 | 1.5526E-05 | 9.7325E-09 | -1.4757E-11 | 3.0309E-14 |
| 29 | -0.7776 | 5.3601E-06 | 2.8112E-08 | -1.411E-10 | 2.941E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.292 | mm | 0.0612 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.004 | mm | 0.148 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 19.88 | mm | 0.0795 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 26.748 | mm | 0.107 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
