# Zoom lens, 12 elements, 14.552 to 140.007 mm, f/3.77 to 4.61

- lens: US6483648B1/example-12
- source: US6483648B1
- example: Example 12, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.552 to 140.007
- f_number: 3.77 to 4.61
- half_field_deg: 36.85 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.552 to 140.007 mm at f/3.77 to 4.61, with a half field of
36.85 to 4.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.552 | 3.774 | 36.85 | 0.778 | 29.032 | 10.019 | 4.093 | 14.116 | 26.992142 |
| 2 | 46.776 | 4.39 | 12.05 | 24.541 | 8.977 | 13.654 | 2.113 | 13.418 | 47.883239 |
| 3 | 140.007 | 4.61 | 4.05 | 46.406 | 0.1 | 20 | 1.089 | 11.011 | 50.061336 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.816 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 57.08 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -595.877 | 0.1 | air |  |
| 4 | 51.891 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 159.655 | d5 | air |  |
| 6 | 60.918 | 0.85 | 1.801 / 34.97 | element 4, asphere |
| 7 | 13.633 | 6.759 | air |  |
| 8 | -30.855 | 0.85 | 1.744 / 44.78 | element 5, asphere |
| 9 | 22.17 | 0.1 | air |  |
| 10 | 21.443 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -37.46 | 1.54 | air |  |
| 12 | -18.028 | 0.75 | 1.741 / 52.64 | element 7 |
| 13 | -51.094 | d13 | air |  |
| 14 | infinity | 1.132 | air | stop |
| 15 | 21.53 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -30.476 | d16 | air |  |
| 17 | -33.63 | 0.75 | 1.7725 / 49.6 | element 9 |
| 18 | 37.54 | d18 | air |  |
| 19 | 34.66 | 4.369 | 1.497 / 81.54 | element 10 |
| 20 | -13.974 | 0.6 | 1.80518 / 25.42 | element 11 |
| 21 | -20.668 | d21 | air |  |
| 22 | 24.634 | 2.383 | 1.60311 / 60.64 | element 12, asphere |
| 23 | 66.482 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.1433E-07 | 1.0353E-08 | 5.3072E-11 | 0 |
| 8 | 0 | 9.3299E-06 | -3.4823E-08 | -7.3408E-10 | 4.7042E-12 |
| 15 | 0 | -2.8541E-05 | -1.0861E-08 | 5.2954E-10 | -5.5308E-12 |
| 22 | 0 | 8.4723E-06 | 1.4247E-08 | -7.7053E-11 | -3.9331E-14 |
| 23 | 0 | 2.3171E-05 | 1.9749E-08 | -9.1947E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.552 | mm | 0.0582 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.992 | mm | 0.108 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 46.776 | mm | 0.187 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.883 | mm | 0.192 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 140.007 | mm | 0.56 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.064 | mm | 0.2 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
