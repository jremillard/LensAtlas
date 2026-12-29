# Zoom lens, 8 elements, 29.016 to 120.908 mm, f/5.79 to 15.45

- lens: US6906869B2/example-4
- source: US6906869B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.016 to 120.908
- f_number: 5.79 to 15.45
- half_field_deg: 36.67 to 10.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera comprising the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 29.016 to 120.908 mm at f/5.79
to 15.45, with a half field of 36.67 to 10.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 29.016 | 5.79 | 36.675 | 13.14 | 6.614029 |
| 2 | 59.372 | 9.46 | 20.185 | 5 | 36.158776 |
| 3 | 120.908 | 15.45 | 10.185 | 1.04 | 96.02233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.817 | 1.3 | 1.804 / 46.57 | element 1 |
| 2 | 9.854 | 4.33 | 1.70154 / 41.24 | element 2 |
| 3 | -140.027 | 0.2 | air |  |
| 4 | 16.159 | 1.3 | 1.69895 / 30.13 | element 3 |
| 5 | 10.451 | 3.73 | 1.48749 / 70.23 | element 4 |
| 6 | -115.408 | 1.81 | air |  |
| 7 | 22.554 | 3.69 | 1.58313 / 59.46 | element 5, asphere |
| 8 | -23.66 | 0.95 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -63.591 | 1.8 | 1.52542 / 55.78 | element 6, asphere |
| 11 | -70.359 | 0.6 | air |  |
| 12 | -70.359 | 2.6 | 1.64769 / 33.79 | element 7 |
| 13 | -27.718 | 3.8 | air |  |
| 14 | -10.612 | 1.52 | 1.741 / 52.64 | element 8 |
| 15 | -110.575 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 6.28265E-06 | 1.22448E-06 | 1.72332E-08 | -3.54339E-10 |
| 8 | 0 | 6.27147E-05 | 1.41073E-06 | 4.72045E-09 | -1.35198E-10 |
| 10 | 7.725 | 7.38622E-05 | -2.55344E-07 | 7.82592E-09 | -1.37482E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.016 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 59.372 | mm | 0.237 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.18 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 120.908 | mm | 0.484 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 96.09 | mm | 0.384 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
