# Zoom lens, 9 elements, 6.62 to 45.63 mm, f/3.4 to 5.04

- lens: US7605987B2/example-2
- source: US7605987B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 45.63
- f_number: 3.4 to 5.04
- half_field_deg: 33.18 to 4.915
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and imaging apparatus
incorporating the same". It has 9 elements and 5 aspheric surfaces. The focal length is 6.62 to
45.63 mm at f/3.4 to 5.04. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.4 | 33.18 | 0.52 | 14.73 | 4.18 | 5.05 |
| 2 | 17.07 | 4.38 | 13.02 | 6.36 | 7.76 | 9.77 | 5.55 |
| 3 | 45.63 | 5.04 | 4.915 | 11.56 | 0.74 | 14.11 | 3.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.78 | 0.79 | 1.92286 / 20.88 | element 1 |
| 2 | 23.393 | 0.15 | air |  |
| 3 | 16.249 | 3.55 | 1.6935 / 53.2 | element 2 |
| 4 | -35.464 | d4 | air | asphere |
| 5 | -13.697 | 0.9 | 1.52542 / 55.78 | element 3, asphere |
| 6 | 24.869 | 1.53 | air |  |
| 7 | -11.22 | 0.65 | 1.883 / 40.76 | element 4 |
| 8 | 12.355 | 0.25 | air |  |
| 9 | 17.922 | 1.73 | 1.94595 / 17.98 | element 5 |
| 10 | -52.553 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.18 | 2.5 | 1.51633 / 64.14 | element 6, asphere |
| 13 | -20.541 | 0.15 | air | asphere |
| 14 | 5.398 | 0.9 | 1.48749 / 70.44 | element 7 |
| 15 | 6.09 | 0.45 | 2.00069 / 25.46 | element 8 |
| 16 | 3.199 | d16 | air |  |
| 17 | 19.649 | 3.14 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -17.808 | d18 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.76967E-05 | -9.03295E-08 | 5.74061E-10 | -3.25169E-12 | 0 |
| 5 | 0 | 6.61548E-04 | -6.48944E-06 | 1.04474E-07 | -4.14549E-10 | 0 |
| 12 | 0 | -1.12574E-03 | -1.51196E-05 | -3.78767E-06 | 3.6074E-07 | 0 |
| 13 | 0 | 8.69087E-04 | 4.01657E-05 | -6.48254E-06 | 1.0557E-06 | 0 |
| 17 | 0 | 2.26505E-04 | 5.26489E-06 | 3.2667E-09 | -8.79532E-09 | 1.86304E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 17.07 | mm | 0.0683 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 45.63 | mm | 0.183 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
