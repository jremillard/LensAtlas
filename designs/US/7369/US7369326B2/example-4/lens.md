# Zoom lens, 10 elements, 7.88 to 22.47 mm, f/3.32 to 5.1

- lens: US7369326B2/example-4
- source: US7369326B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.88 to 22.47
- f_number: 3.32 to 5.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photot Imaging, Inc. from the patent "Imaging optical system and image
pickup apparatus". It has 10 elements and 4 aspheric surfaces. The focal length is 7.88 to 22.47 mm
at f/3.32 to 5.1. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 7.88 | 3.32 | not given | 0.6 | 9.07 | 1.69 |
| 2 | 13.4 | 4.36 | not given | 2.84 | 4.48 | 6.28 |
| 3 | 22.47 | 5.1 | not given | 7.48 | 1.28 | 9.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.163 | 0.73 | 1.747459 / 21.29 | element 1 |
| 2 | 11.083 | 1.72 | air | asphere |
| 3 | 13.632 | 2.8 | 1.873695 / 34.66 | element 2 |
| 4 | -42.387 | d4 | air |  |
| 5 | -36.943 | 0.6 | 1.883 / 40.79 | element 3 |
| 6 | 10.324 | 1.24 | air |  |
| 7 | infinity | 6.42 | air |  |
| 8 | infinity | 0.5 | air |  |
| 9 | infinity | 0.6 | 1.679508 / 54.51 | element 4 |
| 10 | 9.339 | 1.11 | 1.851996 / 25.43 | element 5 |
| 11 | 42.613 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 7.028 | 7.15 | 1.808463 / 45.99 | element 6 |
| 14 | -8.932 | 0.14 | air |  |
| 15 | -7.9 | 0.6 | 1.983763 / 19.71 | element 7 |
| 16 | 110.279 | 3.5 | air | asphere |
| 17 | 16.558 | 1.65 | 1.84666 / 23.82 | element 8 |
| 18 | 8.125 | d18 | air |  |
| 19 | 29.672 | 0.7 | 1.869792 / 32.58 | element 9 |
| 20 | 18.182 | 0.97 | air |  |
| 21 | 16.066 | 3.11 | 1.53048 / 55.72 | element 10, asphere |
| 22 | -12.704 | 1.44 | air | asphere |
| 23 | infinity | 0.8 | 1.54426 / 69.6 |  |
| 24 | infinity | 0.1 | air |  |
| 25 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.31495E-06 | -9.76422E-08 | 3.18969E-09 | -4.72902E-11 |
| 16 | 0 | 1.02291E-03 | 2.62586E-05 | 5.76069E-07 | 5.03795E-08 |
| 21 | 0 | 2.63373E-04 | -4.32951E-06 | 2.37044E-07 | 0 |
| 22 | 0 | 5.89313E-04 | -1.18035E-05 | 1.91559E-07 | 3.32403E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.88 | mm | 0.0315 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13.4 | mm | 0.0536 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 22.47 | mm | 0.0899 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text has the stop between the second and the third lens group. Surface 12 is the plane there.
- The patent prints the labels A8 A8 for the last two terms of surface 2, and A4 A6 A4 A6 for the
  four of surface 16. They are read as A8 A10 and A4 A6 A8 A10.
