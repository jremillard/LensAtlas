# Zoom lens, 7 elements, 4.399 to 12.331 mm, f/2.942 to 5.211

- lens: US8699145B2/example-3
- source: US8699145B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.399 to 12.331
- f_number: 2.942 to 5.211
- half_field_deg: 32.01 to 12.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 7 elements and 9 aspheric
surfaces. The focal length is 4.399 to 12.331 mm at f/2.942 to 5.211, with a half field of 32.01 to
12.57 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.399 | 2.942 | 32.01 | 1.1 | 8.74 | 2.3 |
| 2 | 8.103 | 4.031 | 18.75 | 2.96 | 3.133 | 6.047 |
| 3 | 12.331 | 5.211 | 12.57 | 1.096 | 1.395 | 9.649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.675 | 0.75 | 1.7725 / 49.6 | element 1 |
| 2 | 12.107 | 1.5 | air |  |
| 3 | 20.834 | 1.5 | 1.585 / 29 | element 2, asphere |
| 4 | 24.481 | 1 | air | asphere |
| 5 | infinity | 7.5 | 1.713 / 53.9 |  |
| 6 | infinity | d6 | air |  |
| 7 | 16.655 | 1.15 | 1.585 / 29 | element 3, asphere |
| 8 | -28.017 | 0.46 | air | asphere |
| 9 | -5.502 | 0.58 | 1.48749 / 70.4 | element 4 |
| 10 | 13.338 | d10 | air |  |
| 11 | infinity | 0.13 | air | stop |
| 12 | 2.99 | 1.84 | 1.497 / 81.6 | element 5, asphere |
| 13 | -10.902 | 0.06 | air |  |
| 14 | 6.639 | 0.6 | 1.6142 / 26 | element 6, asphere |
| 15 | 3.257 | d15 | air | asphere |
| 16 | -17.525 | 0.8 | 1.585 / 29 | element 7, asphere |
| 17 | -14.426 | 0.37 | air | asphere |
| 18 | infinity | 0.368 | 1.51633 / 64.1 |  |
| 19 | infinity | 5.2427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 3.509335 | 2.755611E-04 | 1.460797E-06 | -1.05426E-08 | 1.267022E-09 | 0 | 0 | 0 |
| 4 | -0.09452414 | 1.216176E-04 | 1.787719E-06 | 0 | 0 | 0 | 0 | 0 |
| 7 | -36.69898 | -1.128726E-03 | -1.129927E-04 | -2.250614E-06 | 8.683077E-07 | 7.197789E-08 | -3.320164E-09 | 0 |
| 8 | 84.46368 | -2.561455E-03 | -6.782921E-05 | 7.884073E-06 | 1.483586E-06 | 0 | 0 | 0 |
| 12 | -0.7591143 | 1.692338E-03 | -9.205934E-06 | 0 | 0 | 0 | 0 | 0 |
| 14 | -2.273233 | -1.141013E-04 | -2.773267E-05 | -1.349021E-05 | -1.719046E-06 | 0 | 0 | 0 |
| 15 | 0.9138825 | 2.570563E-03 | 3.998257E-04 | -8.989558E-06 | 1.032031E-05 | 4.901501E-06 | -5.200339E-07 | -6.488491E-07 |
| 16 | -141.9108 | -2.588241E-03 | 3.250682E-04 | 0 | 0 | 0 | 0 | 0 |
| 17 | -84.01693 | -2.98794E-03 | 2.571922E-04 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.399 | mm | 0.0176 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.103 | mm | 0.0324 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.331 | mm | 0.0493 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.2427 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.2427 | mm | 0.043 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.2427 | mm | 0.03 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
