# Zoom lens, 11 elements, 1 to 2.822 mm, f/3.58 to 5.8

- lens: US10133040B2/example-3
- source: US10133040B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.822
- f_number: 3.58 to 5.8
- half_field_deg: 29.02 to 10.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, an optical apparatus, and a
manufacturing method of the zoom lens". It has 11 elements and 7 aspheric surfaces. The focal length
is 1 to 2.822 mm at f/3.58 to 5.8, with a half field of 29.02 to 10.59 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.57913 | 29.0182 | 0.0301 | 0.67781 | 0.11854 | 0.55912 | 0.42708 |
| 2 | 1.63634 | 4.48247 | 17.7875 | 0.25772 | 0.30314 | 0.09576 | 0.49568 | 0.93318 |
| 3 | 2.82177 | 5.80288 | 10.5917 | 0.62245 | 0.09948 | 0.07388 | 1.18643 | 1.0778 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4055 | 0.0291 | 1.92286 / 20.88 | element 1 |
| 2 | 1.8706 | 0.1054 | 1.883 / 40.66 | element 2 |
| 3 | -8.6752 | d3 | air |  |
| 4 | 4.2131 | 0.0364 | 1.816 / 46.59 | element 3 |
| 5 | 0.6642 | 0.2 | air |  |
| 6 | -1.0612 | 0.0727 | 1.618 / 63.34 | element 4, asphere |
| 7 | 7.2726 | 0.0364 | air | asphere |
| 8 | 0.9209 | 0.0621 | 1.92286 / 20.88 | element 5 |
| 9 | 1.6374 | d9 | air |  |
| 10 | infinity | 0.0545 | air | stop |
| 11 | 0.6296 | 0.1084 | 1.6972 / 53.29 | element 6, asphere |
| 12 | -7.0731 | 0.0036 | air | asphere |
| 13 | 0.8007 | 0.1091 | 1.496997 / 81.61 | element 7 |
| 14 | -1.3105 | 0.0364 | 1.903658 / 31.31 | element 8 |
| 15 | 1.3795 | 0.1091 | air |  |
| 16 | 3.6363 | 0.0727 | 1.59319 / 67.9 | element 9 |
| 17 | -0.7884 | d17 | air | asphere |
| 18 | -0.7782 | 0.0545 | 1.58913 / 61.22 | element 10, asphere |
| 19 | 1.0909 | d19 | air | asphere |
| 20 | 1.2692 | 0.1455 | 1.618 / 63.34 | element 11 |
| 21 | 3.6363 | d21 | air |  |
| 22 | infinity | 0.0255 | 1.5168 / 63.88 |  |
| 23 | infinity | 0.0545 | air |  |
| 24 | infinity | 0.0255 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.0182 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.4187E-01 | -2.276E+00 | 2.5912E+01 | -1.0907E+02 |
| 7 | 0 | 6.3257E-01 | -6.1931E-01 | 7.8691E+00 | 0 |
| 11 | 0 | 5.9853E-01 | 1.7723E+00 | 5.9018E+00 | 3.7762E+01 |
| 12 | 0 | 9.9096E-01 | -1.4495E+00 | 0 | 0 |
| 17 | 0 | 2.3005E+00 | 6.4907E+00 | 0 | 0 |
| 18 | 0 | 1.2244E+01 | -2.2325E+02 | 2.7489E+03 | -1.7961E+04 |
| 19 | 0 | 1.1244E+01 | -1.9861E+02 | 2.2433E+03 | -1.2878E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.533 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.0182 deg, position 1 | 0.524 | mm | 0.0105 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.63634 | mm | 0.00655 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.03947 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 2.82177 | mm | 0.0113 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.18408 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
