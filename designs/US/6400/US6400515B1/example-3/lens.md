# Zoom lens, 13 elements, 7.3 to 42 mm, f/3.26 to 4.12

- lens: US6400515B1/example-3
- source: US6400515B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.3 to 42
- f_number: 3.26 to 4.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 13 elements and 5 aspheric
surfaces. The focal length is 7.3 to 42 mm at f/3.26 to 4.12. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.3 | 3.26 | not given | 0.5 | 14.981 | 4.773 | 0.4 | 4.989181 |
| 2 | 17.2 | 3.58 | not given | 8.861 | 6.62 | 2.488 | 2.685 | 5.00222 |
| 3 | 42 | 4.12 | not given | 14.981 | 0.5 | 0.2 | 4.973 | 4.973919 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.1 | 0.8 | 1.8335 / 21 | element 1 |
| 2 | 25.197 | 4.072 | 1.48749 / 70.44 | element 2 |
| 3 | -98.604 | 0.1 | air |  |
| 4 | 19.021 | 2.041 | 1.63412 / 56.85 | element 3 |
| 5 | 36.02 | d5 | air |  |
| 6 | 49.673 | 0.75 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 7.233 | 4.595 | air | asphere |
| 8 | -9.793 | 0.7 | 1.48749 / 70.44 | element 5 |
| 9 | 12.8 | 1.273 | 1.8335 / 21 | element 6 |
| 10 | 60.435 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 15.868 | 1.517 | 1.7545 / 51.57 | element 7 |
| 13 | -296.209 | 0.01 | air |  |
| 14 | -296.203 | 1 | 1.84666 / 23.82 | element 8 |
| 15 | 35.961 | d15 | air | asphere |
| 16 | 6.619 | 3.473 | 1.5638 / 47.92 | element 9 |
| 17 | -24.792 | 1.309 | air |  |
| 18 | -23.223 | 1 | 1.84666 / 23.82 | element 10, asphere |
| 19 | 11.411 | 1.585 | air | asphere |
| 20 | 12.595 | 2.498 | 1.58242 / 60.28 | element 11 |
| 21 | -13.465 | d21 | air |  |
| 22 | 41.84 | 0.8 | 1.7545 / 51.57 | element 12 |
| 23 | 5.885 | 0.245 | air |  |
| 24 | 6.199 | 2.016 | 1.59891 / 35.03 | element 13 |
| 25 | 16.34 | 1 | air |  |
| 26 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.9 | 2.9472E-05 | 1.9378E-06 | -2.3877E-08 | 0 |
| 7 | -0.9 | -6.0653E-06 | 2.0752E-06 | 1.768E-07 | 0 |
| 15 | -0.9 | 3.2613E-05 | 2.1765E-06 | -2.2337E-07 | 8.9525E-09 |
| 18 | -0.9 | -5.0533E-04 | 6.5302E-06 | -2.6699E-07 | 0 |
| 19 | -0.9 | 4.626E-04 | 1.8637E-05 | 2.5741E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17.2 | mm | 0.0688 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
