# Zoom lens, 13 elements, 28.1 to 81.2 mm, f/3.7 to 5.8

- lens: US10698188B2/example-3
- source: US10698188B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.1 to 81.2
- f_number: 3.7 to 5.8
- half_field_deg: 39 to 14.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, imaging
apparatus, and method for manufacturing variable magnification optical system". It has 13 elements
and 3 aspheric surfaces. The focal length is 28.1 to 81.2 mm at f/3.7 to 5.8, with a half field of
39 to 14.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.1 | 3.7 | 39 | 3 | 16.88 | 4.24 | 9.96 | 14.66 |
| 2 | 40.6 | 4.9 | 28.15 | 0.1 | 8.08 | 4.86 | 9.34 | 25.76 |
| 3 | 81.2 | 5.8 | 14.05 | 35.55 | 1.2 | 5.09 | 9.11 | 31.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.3898 | 2 | 1.80518 / 25.45 | element 1 |
| 2 | 38.682 | 11 | 1.63854 / 55.34 | element 2 |
| 3 | 343.2075 | d3 | air |  |
| 4 | 129.4511 | 1.5 | 1.804 / 46.6 | element 3, asphere |
| 5 | 14.8481 | 8.8 | air |  |
| 6 | -162.5392 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 30.4039 | 0.1 | air |  |
| 8 | 23.1811 | 4 | 1.7552 / 27.57 | element 5 |
| 9 | 232.6964 | d9 | air |  |
| 10 | 21.4215 | 3 | 1.48749 / 70.32 | element 6 |
| 11 | -94.2244 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 74.0303 | 4 | 1.61881 / 63.85 | element 7, asphere |
| 14 | -13.2841 | 1 | 1.6727 / 32.19 | element 8 |
| 15 | -42.7602 | 2 | air |  |
| 16 | -60 | 2.8 | 1.7552 / 27.57 | element 9 |
| 17 | -15.8382 | 1 | 1.6727 / 32.19 | element 10 |
| 18 | 42 | 2 | air |  |
| 19 | 110.9609 | 2 | 1.54072 / 46.97 | element 11 |
| 20 | -40.9338 | d20 | air |  |
| 21 | -250 | 4 | 1.58913 / 61.22 | element 12 |
| 22 | -36 | 3.7 | air | asphere |
| 23 | -20.9907 | 2.2 | 1.63854 / 55.34 | element 13 |
| 24 | -271.6504 | d24 | air |  |
| 25 | infinity | 2 | 1.5168 / 63.88 |  |
| 26 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.61235E-06 | 3.8774E-09 | -1.26453E-11 | 2.36388E-14 |
| 13 | 0 | -2.55225E-05 | -2.85293E-08 | -2.25512E-09 | 2.62109E-11 |
| 22 | 0 | 7.13545E-06 | -3.87577E-08 | 4.32982E-10 | -1.32702E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.1 | mm | 0.112 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.0 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 40.6 | mm | 0.162 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 81.2 | mm | 0.325 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
