# Zoom lens, 7 elements, 5.9 to 16.89 mm, f/3.6 to 5.1

- lens: US7388716B2/example-1
- source: US7388716B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 16.89
- f_number: 3.6 to 5.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable magnification optical system and
imaging device". It has 7 elements and 3 aspheric surfaces. The focal length is 5.9 to 16.89 mm at
f/3.6 to 5.1. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.9 | 3.6 | not given | 10.731 | 5.71 | 1.257 |
| 2 | 11.81 | 4.2 | not given | 1.742 | 8.993 | 3.816 |
| 3 | 16.89 | 5.1 | not given | 1.211 | 15.989 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.246 | 0.8 | 1.85 / 40.04 | element 1 |
| 2 | 4.22 | 1.247 | air | asphere |
| 3 | 5.998 | 1.191 | 1.81895 / 23.12 | element 2 |
| 4 | 11.198 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.512 | 2.015 | 1.85 / 40.04 | element 3, asphere |
| 7 | -8.371 | 0.71 | 1.7028 / 26.43 | element 4 |
| 8 | 3.442 | 0.615 | air |  |
| 9 | 12.62 | 0.789 | 1.70349 / 42.65 | element 5 |
| 10 | -27.987 | d10 | air |  |
| 11 | -12.185 | 0.7 | 1.7467 / 24.4 | element 6 |
| 12 | -43.363 | 0.1 | air |  |
| 13 | 13.761 | 1.831 | 1.71348 / 53.06 | element 7, asphere |
| 14 | -14.006 | d14 | air |  |
| 15 | infinity | 0.5 | 1.54426 / 69.6 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -0.00047608656 | -8.0680127e-05 | 5.6917948e-06 | -4.5353733e-07 |
| 6 | 0 | -0.00075860269 | -2.6398771e-05 | -1.9583039e-06 | -1.2760804e-07 |
| 13 | 0 | -0.00024505436 | 7.6993986e-06 | -4.2542935e-07 | 1.2290292e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.81 | mm | 0.0472 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 16.89 | mm | 0.0676 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
