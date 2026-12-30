# Zoom lens, 9 elements, 1.975 to 5.703 mm, f/2.32 to 4

- lens: US6614599B1/example-10
- source: US6614599B1
- example: Example 10 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.975 to 5.703
- f_number: 2.32 to 4
- half_field_deg: 38.1 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 9 elements and 3 aspheric surfaces. The focal length is 1.975 to 5.703 mm at
f/2.32 to 4, with a half field of 38.1 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1.975 | 2.32 | 38.1 | 8.58 | 0.23 | 1.961918 |
| 2 | 2.213 | 2.42 | 34.8 | 7.16 | 0.57 | 1.934187 |
| 3 | 5.703 | 4 | 13.9 | 0.45 | 5.3 | 1.077601 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.948 | 0.5 | 1.6968 | element 1 |
| 2 | 5.328 | 1.27 | air |  |
| 3 | 30.813 | 0.45 | 1.6968 | element 2 |
| 4 | 6.338 | 1.43 | air |  |
| 5 | -10.493 | 0.41 | 1.883 | element 3 |
| 6 | -1954.465 | 0.6 | air |  |
| 7 | -9.386 | 0.78 | 1.80518 | element 4 |
| 8 | -5.266 | d8 | air |  |
| 9 | infinity | 0.77 | air | stop |
| 10 | 2.711 | 0.92 | 1.60311 | element 5, asphere |
| 11 | -8.179 | 0.99 | air |  |
| 12 | 59.968 | 0.46 | 1.61272 | element 6, asphere |
| 13 | -5.078 | 0.23 | 1.74077 | element 7 |
| 14 | 1.993 | 0.58 | air |  |
| 15 | 3.332 | 0.5 | 1.60342 | element 8 |
| 16 | 24.187 | d16 | air |  |
| 17 | 40.169 | 2.06 | 1.56384 | element 9, asphere |
| 18 | -3.967 | d18 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -6.90936E-03 | -2.33335E-04 | -3.03337E-04 | 4.13358E-05 |
| 12 | 0 | 3.78672E-03 | -7.39104E-04 | 9.77894E-04 | 6.87146E-06 |
| 17 | 0 | -1.3284E-02 | -5.56828E-04 | -1.76574E-04 | 5.44032E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.975 | mm | 0.0079 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 2.213 | mm | 0.00885 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 5.703 | mm | 0.0228 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints one space between surface 18 and the image, 2.52. It fits the first position
  within 0.6, not exactly. At the other positions the calculated image is nearer, so the last lens
  has to move as well. The printed focal lengths follow at all three positions and do not depend on
  this space.
- Misprint corrected: the half field of the second position is printed as 24.8 degrees and taken as
  34.8. Then real rays reach the same image height as at the other two positions, 1.50 mm, the height
  that the text prints; with 24.8 degrees it is 1.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
