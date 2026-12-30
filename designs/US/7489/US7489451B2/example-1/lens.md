# Zoom lens, 14 elements, 6 to 93 mm, f/2.88 to 4.48

- lens: US7489451B2/example-1
- source: US7489451B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 93
- f_number: 2.88 to 4.48
- half_field_deg: 7.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking lens system and image
capturing apparatus". It has 14 elements and 3 aspheric surfaces. The focal length is 6 to 93 mm at
f/2.88 to 4.48, with a half field of 7.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | 7.735 | 1 | 22.148 | 2.51 | 8.251 | 0.99936 |
| 2 | 23.63 | 3.8 | not given | 16.824 | 5.182 | 4.194 | 14.72 | 0.99947 |
| 3 | 93 | 4.48 | not given | 28.406 | 1.153 | 23.349 | 1 | 1.001572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.592 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 34.012 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 34.012 | 4.828 | 1.497 / 81.61 | element 3 |
| 4 | -401.072 | 0.1 | air |  |
| 5 | 29.243 | 3.704 | 1.713 / 53.94 | element 4 |
| 6 | 79.633 | d6 | air |  |
| 7 | 47.466 | 1.1 | 1.883 / 40.79 | element 5 |
| 8 | 7.783 | 6.027 | air |  |
| 9 | -19.146 | 0.9 | 1.497 / 81.61 | element 6 |
| 10 | 10.715 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 10.715 | 2.34 | 1.84666 / 23.78 | element 8 |
| 12 | 35.459 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 9.256 | 1.823 | 1.497 / 81.61 | element 9, asphere |
| 15 | 44.034 | 5.722 | air |  |
| 16 | -169.73 | 2.019 | 1.497 / 81.61 | element 10 |
| 17 | -6.927 | 1.069 | air |  |
| 18 | -6.076 | 0.9 | 1.71736 / 29.5 | element 11 |
| 19 | -12.756 | d19 | air |  |
| 20 | 15.521 | 2.131 | 1.53048 / 55.72 | element 12, asphere |
| 21 | -45.628 | 0.01 | 1.514 / 42.83 | element 13 |
| 22 | -45.628 | 0.9 | 1.62017 / 24.01 | element 14 |
| 23 | -1775.757 | d23 | air | asphere |
| 24 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -1.5717526E-04 | -1.9389654E-06 | -1.5573656E-07 | 6.9643896E-09 | -4.9551177E-10 |
| 20 | 0 | -3.4607537E-05 | -6.1736587E-07 | 3.633422E-07 | -1.2239069E-08 | 0 |
| 23 | 0 | -1.0389724E-05 | -2.9111256E-06 | 6.4550962E-07 | -2.7171011E-08 | 2.6629674E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 23.63 | mm | 0.0945 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 93 | mm | 0.372 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
