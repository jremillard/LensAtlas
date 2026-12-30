# Zoom lens, 14 elements, 6.45 to 62.52 mm, f/3.47 to 4.97

- lens: US7508593B2/example-8
- source: US7508593B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 62.52
- f_number: 3.47 to 4.97
- half_field_deg: 30.265 to 3.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 14 elements
and 6 aspheric surfaces. The focal length is 6.45 to 62.52 mm at f/3.47 to 4.97. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.47 | 30.265 | 0.7 | 12.84 | 15.57 | 4.88 | 11.85 |
| 2 | 20.16 | 4.18 | 9.875 | 8.09 | 5.45 | 7.34 | 12.22 | 12.68 |
| 3 | 62.52 | 4.97 | 3.27 | 13.04 | 0.5 | 0.5 | 28.73 | 3.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.969 | 1.27 | 1.92286 / 20.88 | element 1 |
| 2 | 29.773 | 1.66 | air |  |
| 3 | infinity | 20 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 118.788 | 3.03 | 1.6968 / 55.53 | element 2 |
| 6 | -41.882 | 0.2 | air |  |
| 7 | 20.258 | 4.33 | 1.6935 / 53.21 | element 3, asphere |
| 8 | -228.209 | d8 | air | asphere |
| 9 | -167.187 | 1 | 1.8061 / 40.92 | element 4 |
| 10 | 7.942 | 1.6 | air | asphere |
| 11 | 26.93 | 0.75 | 1.834 / 37.16 | element 5 |
| 12 | 10.513 | 2.29 | 1.92286 / 20.88 | element 6 |
| 13 | 28.599 | d13 | air |  |
| 14 | 25.33 | 1.8 | 1.92286 / 20.88 | element 7 |
| 15 | -270.033 | 0.5 | air |  |
| 16 | infinity | 2.41 | air | stop |
| 17 | -18.853 | 0.76 | 1.834 / 37.16 | element 8 |
| 18 | 219.519 | d18 | air |  |
| 19 | 11.5 | 4.09 | 1.497 / 81.54 | element 9, asphere |
| 20 | -16.31 | 0.2 | air | asphere |
| 21 | 32.783 | 2.15 | 1.48749 / 70.23 | element 10 |
| 22 | -45.231 | 0.2 | air |  |
| 23 | 68.449 | 3.2 | 1.6968 / 55.53 | element 11 |
| 24 | -10.578 | 0.68 | 1.834 / 37.16 | element 12 |
| 25 | 17.152 | d25 | air |  |
| 26 | -13.105 | 0.63 | 1.834 / 37.16 | element 13 |
| 27 | 19.391 | 4.02 | 1.58313 / 59.46 | element 14 |
| 28 | -8.344 | d28 | air | asphere |
| 29 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -7.17081E-06 | -1.49746E-07 | 1.35315E-11 | -6.79509E-13 |
| 8 | 0 | 4.43943E-06 | -2.29259E-07 | 9.40226E-10 | -2.12773E-12 |
| 10 | 0 | -2.62256E-04 | -1.74494E-06 | -2.17998E-09 | -1.08739E-09 |
| 19 | 0 | -1.33519E-04 | 3.00014E-06 | -1.44178E-07 | 2.64796E-09 |
| 20 | 0 | 8.41243E-05 | 3.52323E-06 | -1.74137E-07 | 3.23663E-09 |
| 28 | 0 | 2.44471E-04 | -9.76638E-08 | 9.98125E-08 | -2.25926E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 20.16 | mm | 0.0806 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 62.52 | mm | 0.25 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
