# Zoom lens, 5 elements, 29 to 67.7 mm, f/4.69 to 8.26

- lens: US5850312A/example-6
- source: US5850312A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.7
- f_number: 4.69 to 8.26
- half_field_deg: 36.35 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit zoom lens". It has 5 elements
and 4 aspheric surfaces. The focal length is 29 to 67.7 mm at f/4.69 to 8.26, with a half field of
36.35 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 |
|---|---|---|---|---|---|---|
| 1 | 29 | 4.69 | 36.35 | 2.3 | 11.84 | 6.44374 |
| 2 | 45.6 | 6.18 | 25.45 | 1.9 | 5.87 | 22.710513 |
| 3 | 67.7 | 8.26 | 17.75 | 3.2 | 2.44 | 44.505991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.041 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -20.148 | d2 | air |  |
| 3 | -96.773 | 5.85 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 47.554 | 7.39 | 1.58913 / 61.18 | element 3 |
| 5 | -11.445 | 1 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | -37.285 | 2.4 | 1.6398 / 34.48 | element 4 |
| 8 | -21.383 | 4.58 | air | asphere |
| 9 | -10.774 | 1.8 | 1.7865 / 50 | element 5 |
| 10 | -75.132 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.4151E-06 | 6.8851E-07 | -4.8859E-09 | 0 |
| 3 | 40.0051 | -1.3598E-04 | -2.1459E-06 | 1.6093E-08 | -2.4295E-10 |
| 5 | 0 | 1.3462E-05 | 2.4192E-07 | -7.5276E-10 | 0 |
| 8 | -6.3465 | -1.3278E-04 | -3.7666E-07 | 1.3005E-08 | -1.5651E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.44 | mm | 0.0258 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 45.6 | mm | 0.182 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.71 | mm | 0.0908 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.51 | mm | 0.178 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
