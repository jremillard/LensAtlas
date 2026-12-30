# Zoom lens, 6 elements, 26 to 60 mm, f/4.8 to 8.5

- lens: US5793532A/example-11
- source: US5793532A
- example: Example 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26 to 60
- f_number: 4.8 to 8.5
- half_field_deg: 32.9 to 15.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 26 to 60 mm at f/4.8 to 8.5, with a half field of 32.9 to
15.85 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 26 | 4.8 | 32.9 | 11.6276 | 0.2052 | 15.2554 | 6.396197 |
| 2 | 39.6 | 6.4 | 23.85 | 11.8655 | 0.9917 | 10.5359 | 20.682062 |
| 3 | 60 | 8.5 | 15.85 | 3 | 1.5716 | 9.2359 | 33.619832 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.8661 | 1.3 | 1.72916 / 54.68 | element 1 |
| 2 | -3287.3298 | d2 | air | asphere |
| 3 | 44.4545 | 2 | 1.60342 / 38.01 | element 2 |
| 4 | -60.6215 | 0.3 | air |  |
| 5 | -25.4522 | 1.25 | 1.76182 / 26.52 | element 3, asphere |
| 6 | 52.7967 | d6 | air |  |
| 7 | 10.7441 | 1.745 | 1.72342 / 37.95 | element 4 |
| 8 | 6.5882 | 4.403 | 1.54072 / 47.2 | element 5 |
| 9 | -13.196 | 0.8 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | -9.3982 | 1.4 | 1.72916 / 54.68 | element 6, asphere |
| 12 | -44.8312 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.4728E-06 | -6.6174E-08 | 1.0863E-09 | -6.7513E-12 |
| 5 | 0 | -1.0836E-04 | -5.116E-07 | -2.0619E-08 | 2.7576E-10 |
| 9 | 0 | 3.1244E-05 | 7.3573E-09 | -1.7945E-09 | 5.5525E-11 |
| 11 | 0 | -1.2192E-05 | -1.7153E-06 | 6.6287E-08 | -6.9675E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 39.6 | mm | 0.158 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 5, A8. The table gives 2.0619E-08, and this file uses -2.0619E-08
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 10 times smaller, and over the field about 22 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
