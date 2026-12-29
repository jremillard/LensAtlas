# Zoom lens, 6 elements, 30 to 94.65 mm, f/3.27 to 10

- lens: US5691851A/example-61
- source: US5691851A
- example: Example 61, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 94.65
- f_number: 3.27 to 10
- half_field_deg: 35.8 to 12.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 7 aspheric
surfaces. The focal length is 30 to 94.65 mm at f/3.27 to 10, with a half field of 35.8 to 12.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 30 | 3.27 | 35.8 | 5.91 | 2 | 2.39 | 2.19 | 14.07 | 5.20788 |
| 2 | 55.69 | not given | not given | 2.13 | 8.04 | 4.34 | 4.78 | 6.31 | 20.771691 |
| 3 | 94.65 | 10 | 12.9 | 1.51 | 0.98 | 1.49 | 10.9 | 2.57 | 63.003426 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.48 | 1.6 | 1.53171 / 48.9 | element 1 |
| 2 | 26.02 | d2 | air | asphere |
| 3 | 22.41 | 3.5 | 1.603 / 65.5 | element 2, asphere |
| 4 | -166.95 | d4 | air |  |
| 5 | 35.84 | 2.5 | 1.51822 / 59 | element 3, asphere |
| 6 | 23.94 | d6 | air |  |
| 7 | infinity | 3.9 | air | stop |
| 8 | -35.74 | 2 | 1.76182 / 26.5 | element 4, asphere |
| 9 | -77.77 | d9 | air |  |
| 10 | 58.7 | 4.5 | 1.72915 / 54.7 | element 5, asphere |
| 11 | -21.35 | d11 | air | asphere |
| 12 | -18.13 | 1.8 | 1.69679 / 55.5 | element 6, asphere |
| 13 | 155.55 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -2.125 | 2.249E-05 | 2.949E-08 | 6.979E-10 |
| 3 | 0.8158 | -8.155E-06 | 3.714E-09 | 6.233E-10 |
| 5 | -4.506 | -3.222E-06 | 2.563E-07 | -1.031E-08 |
| 8 | 34.52 | 1.358E-04 | 1.63E-07 | 7.988E-08 |
| 10 | -16.05 | -1.283E-06 | -3.407E-07 | 2.543E-10 |
| 11 | -7.763 | -4.113E-05 | -1.022E-08 | -1.826E-09 |
| 12 | -1.626 | 4.315E-05 | -3.382E-07 | 6.583E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | lens table of Example 61 in text.md |
| f_2 | focal length | position 2 | 55.69 | mm | 0.223 | printed | lens table of Example 61 in text.md |
| f_3 | focal length | position 3 | 94.65 | mm | 0.379 | printed | lens table of Example 61 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
