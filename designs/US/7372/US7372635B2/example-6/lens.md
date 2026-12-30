# Zoom lens, 10 elements, 6.81 to 19.619 mm, f/3.39 to 4.99

- lens: US7372635B2/example-6
- source: US7372635B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.81 to 19.619
- f_number: 3.39 to 4.99
- half_field_deg: 30.43 to 10.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Optical path bending type zoom lens system and
image taking apparatus including the same". It has 10 elements and 6 aspheric surfaces. The focal
length is 6.81 to 19.619 mm at f/3.39 to 4.99. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.81 | 3.39 | 30.43 | 0.74 | 8.45 | 5.11 | 3.46 | 2.48 | 2.64 |
| 2 | 11.56 | 4.31 | 17.89 | 4.2 | 4.99 | 2.7 | 5.87 | 2.88 | 2.23 |
| 3 | 19.619 | 4.99 | 10.66 | 8.46 | 0.73 | 1.5 | 7.07 | 3.43 | 1.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -277.717 | 0.8 | 1.81333 / 24.93 | element 1 |
| 2 | 9.198 | 1.4 | air |  |
| 3 | infinity | 7.42 | 1.847 / 24 |  |
| 4 | infinity | 0.16 | air |  |
| 5 | 14.077 | 1.9 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -17.667 | d6 | air | asphere |
| 7 | -601.518 | 0.91 | 1.883 / 40.76 | element 3 |
| 8 | 17.121 | 0.77 | air |  |
| 9 | -19.04 | 1.16 | 1.883 / 40.76 | element 4 |
| 10 | 8.5 | 1.25 | 1.84666 / 23.78 | element 5 |
| 11 | -65.492 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.73 | 2.29 | 1.7432 / 49.34 | element 6, asphere |
| 14 | -28.247 | 0.21 | air | asphere |
| 15 | 9.103 | 2.42 | 1.69727 / 44.72 | element 7 |
| 16 | -48.965 | 0.83 | 1.84666 / 23.78 | element 8 |
| 17 | 4.574 | d17 | air |  |
| 18 | 30.747 | 0.8 | 1.84666 / 23.78 | element 9 |
| 19 | 12.728 | d19 | air |  |
| 20 | 143.857 | 3.51 | 1.497 / 81.54 | element 10, asphere |
| 21 | -5.718 | d21 | air | asphere |
| 22 | infinity | 0.93 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.94 | air |  |
| 24 | infinity | 0.53 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.19158E-05 | 3.34002E-06 | -1.08892E-07 | -5.75188E-11 |
| 6 | 0 | 1.31042E-06 | 4.30663E-06 | -1.72904E-07 | 1.4734E-09 |
| 13 | 0 | 2.53436E-04 | 1.89906E-05 | 2.19136E-07 | 1.07325E-07 |
| 14 | 0 | 8.05926E-04 | 4.00283E-05 | -1.91638E-06 | 3.18754E-07 |
| 20 | 0 | -1.84316E-04 | 3.22031E-05 | -4.64601E-07 | -1.47014E-08 |
| 21 | 0 | 9.95128E-04 | 1.57768E-05 | 1.249E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.81 | mm | 0.0272 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 11.56 | mm | 0.0462 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 19.619 | mm | 0.0785 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
