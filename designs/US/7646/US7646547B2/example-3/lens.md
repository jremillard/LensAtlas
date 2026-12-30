# Zoom lens, 6 elements, 7.51 to 21.62 mm, f/3.82 to 6

- lens: US7646547B2/example-3
- source: US7646547B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.62
- f_number: 3.82 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens and image pickup
apparatus equipped with same". It has 6 elements and 6 aspheric surfaces. The focal length is 7.51
to 21.62 mm at f/3.82 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.51 | 3.82 | not given | 17.61 | 2.97 | 8.27 |
| 2 | 13.42 | 4.83 | not given | 7.9 | 5.53 | 12.95 |
| 3 | 21.62 | 6 | not given | 2.54 | 5.19 | 20.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.202 | 0.7 | 1.90366 / 31.32 | element 1, asphere |
| 2 | 11.602 | 2.06 | 1.94595 / 17.98 | element 2, asphere |
| 3 | 100 | d3 | air | asphere |
| 4 | infinity | -0.4 | air |  |
| 5 | 4.895 | 2 | 1.8061 / 40.73 | element 3, asphere |
| 6 | 6.312 | 0.7 | 1.84666 / 23.78 | element 4 |
| 7 | 3.493 | 2 | 1.58313 / 59.38 | element 5 |
| 8 | 7.286 | 0.74 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | 16.641 | 1.44 | 1.497 / 81.54 | element 6, asphere |
| 11 | -17.351 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.96784E-05 | 1.88177E-05 | -6.94583E-07 | 8.21071E-09 |
| 2 | 1.014 | 3.62106E-04 | -3.16045E-05 | 8.37338E-07 | -5.03458E-09 |
| 3 | 0 | 3.52517E-05 | 1.98363E-05 | -8.69684E-07 | 1.24506E-08 |
| 5 | -1.669 | 1.63669E-03 | 1.85525E-05 | -5.86746E-07 | 4.17552E-08 |
| 8 | 0.817 | 2.29412E-03 | 1.47421E-04 | 1.37442E-06 | 2.88869E-07 |
| 10 | 0 | 1.55155E-04 | 1.10296E-05 | -1.02387E-06 | 3.11979E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.84 | mm | 0.0394 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.42 | mm | 0.0537 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.53 | mm | 0.0581 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 21.62 | mm | 0.0865 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 22.17 | mm | 0.0887 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
