# Zoom lens, 6 elements, 7.511 to 21.633 mm, f/2.88 to 4.84

- lens: US7471459B2/example-9
- source: US7471459B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.511 to 21.633
- f_number: 2.88 to 4.84
- half_field_deg: 35.05 to 11.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 7.511 to 21.633 mm
at f/2.88 to 4.84, with a half field of 35.05 to 11.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.511 | 2.88 | 35.055 | 15.42 | 4.1 | 6.28 |
| 2 | 14.6 | 3.86 | 17.635 | 4.74 | 4.19 | 11.59 |
| 3 | 21.633 | 4.84 | 11.915 | 1.07 | 4.41 | 16.78 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.947 | 0.9 | 1.8061 / 40.92 | element 1 |
| 2 | 6.646 | 1.62 | air | asphere |
| 3 | 11.161 | 1.82 | 2.00069 / 25.46 | element 2 |
| 4 | 30.512 | d4 | air |  |
| 5 | infinity | -0.67 | air | stop |
| 6 | 5.808 | 3.51 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 16.319 | 0.6 | 1.84666 / 23.78 | element 4 |
| 8 | 5.2 | 1.36 | 1.58313 / 59.38 | element 5 |
| 9 | 26.43 | d9 | air | asphere |
| 10 | 24.745 | 1.24 | 1.52542 / 55.78 | element 6, asphere |
| 11 | 7929.558 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.702 | 1.2921E-03 | -2.94031E-05 | 6.63852E-07 | -7.48401E-09 |
| 6 | -2.011 | 1.2927E-03 | -8.81428E-06 | 1.57107E-06 | -3.88466E-08 |
| 9 | 0 | 1.94125E-03 | 3.03189E-05 | 1.16357E-05 | 1.55401E-07 |
| 10 | 0 | -1.01517E-04 | 5.70765E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.511 | mm | 0.03 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 14.6 | mm | 0.0584 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 21.633 | mm | 0.0865 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The half field is printed with Example 20, which is the same lens with one plane plate instead of
  two.
