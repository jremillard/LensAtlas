# Zoom lens, 6 elements, 7.904 to 22.84 mm, f/2.97 to 4.95

- lens: US7471459B2/example-8
- source: US7471459B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.904 to 22.84
- f_number: 2.97 to 4.95
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 7.904 to 22.84 mm at
f/2.97 to 4.95. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.904 | 2.97 | not given | 16 | 3.47 | 7.19 |
| 2 | 15.227 | 3.93 | not given | 4.96 | 3.89 | 12.46 |
| 3 | 22.84 | 4.95 | not given | 1 | 5.15 | 17.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.852 | 0.9 | 1.8061 / 40.92 | element 1 |
| 2 | 5.799 | 1.89 | air | asphere |
| 3 | 9.201 | 1.76 | 2.00069 / 25.46 | element 2 |
| 4 | 16.258 | d4 | air |  |
| 5 | infinity | -0.6 | air | stop |
| 6 | 5.636 | 2.63 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 11.974 | 1.71 | 1.80518 / 25.42 | element 4 |
| 8 | 4.09 | 1.25 | 1.58313 / 59.38 | element 5 |
| 9 | 13.539 | d9 | air | asphere |
| 10 | 18.182 | 1.5 | 1.52542 / 55.78 | element 6, asphere |
| 11 | -61.937 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.118 | 4.40772E-04 | -1.79165E-07 | 6.84992E-08 | -4.27115E-10 |
| 6 | -0.831 | 5.53954E-04 | -6.08508E-07 | 1.25836E-06 | -3.07335E-08 |
| 9 | 0 | 1.86701E-03 | 9.48986E-05 | -1.36654E-07 | 1.56679E-06 |
| 10 | 0 | -7.43754E-05 | 7.82756E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.904 | mm | 0.0316 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 15.227 | mm | 0.0609 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 22.84 | mm | 0.0914 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
