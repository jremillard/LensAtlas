# Zoom lens, 7 elements, 5.964 to 17.393 mm, f/2.8 to 5.01

- lens: US7023623B2/table-10
- source: US7023623B2
- example: Table 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.964 to 17.393
- f_number: 2.8 to 5.01
- half_field_deg: 31.5 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using the same". It has 7 elements and 3 aspheric surfaces. The focal length is 5.964
to 17.393 mm at f/2.8 to 5.01, with a half field of 31.5 to 11.6 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.964 | 2.8 | 31.5 | 15.529 | 4.857 | 3.341 | 1.129545 |
| 2 | 10.059 | 3.64 | 19.65 | 7.298 | 11.061 | 2.565 | 1.109536 |
| 3 | 17.393 | 5.01 | 11.6 | 1.65 | 20.065 | 2.314 | 1.073024 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.136 | 1.5 | 1.75016 / 45.1 | element 1 |
| 2 | 5.435 | 2.63 | air | asphere |
| 3 | 10.744 | 1.73 | 1.84666 / 23.8 | element 2 |
| 4 | 24.549 | d4 | air |  |
| 5 | infinity | 0.9 | air | stop |
| 6 | 7.89 | 1.68 | 1.80431 / 40.9 | element 3, asphere |
| 7 | 42.884 | 1.076 | air |  |
| 8 | 9.227 | 1.4 | 1.7725 / 49.6 | element 4 |
| 9 | -78.853 | 0.6 | 1.84666 / 23.8 | element 5 |
| 10 | 5.313 | 0.635 | air |  |
| 11 | 76.126 | 1.2 | 1.834 / 37.3 | element 6 |
| 12 | -23.315 | d12 | air |  |
| 13 | 15.967 | 1.8 | 1.66556 / 54.8 | element 7, asphere |
| 14 | -104.75 | d14 | air |  |
| 15 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.742687 | 1.45088E-05 | 1.70813E-06 | -6.25193E-08 | 7.91262E-10 |
| 6 | -0.604891 | -8.66906E-06 | 1.37873E-06 | -8.55598E-08 | 8.5368E-10 |
| 13 | 0.682611 | -1.27919E-04 | 8.92286E-06 | -4.14031E-07 | 7.67921E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.964 | mm | 0.0239 | printed | lens table of Table 10 in text.md |
| f_2 | focal length | position 2 | 10.059 | mm | 0.0402 | printed | lens table of Table 10 in text.md |
| f_3 | focal length | position 3 | 17.393 | mm | 0.0696 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The letters D, E, F and G of the patent are A4, A6, A8 and A10.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
