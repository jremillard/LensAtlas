# Zoom lens, 8 elements, 6.006 to 17.999 mm, f/2.81 to 4.07

- lens: US6771432B2/lens-table-2
- source: US6771432B2
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.006 to 17.999
- f_number: 2.81 to 4.07
- half_field_deg: 32.4 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 8 elements and 4 aspheric surfaces. The focal length is 6.006 to 17.999 mm at
f/2.81 to 4.07, with a half field of 32.4 to 10.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.00633 | 2.8069 | 32.4 | 0.79862 | 13.68612 | 7.73864 | 1.69904 | 3.54003 |
| 2 | 10.39946 | 3.3441 | 18.9 | 7.41546 | 7.06296 | 4.51502 | 5.23999 | 3.22246 |
| 3 | 17.99885 | 4.0747 | 10.9 | 13.08585 | 1.39894 | 1.19986 | 10.27759 | 1.50021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.1674 | 1 | 1.80518 / 25.42 | element 1 |
| 2 | 10.0082 | 2.8 | air |  |
| 3 | infinity | 12 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 38.3752 | 3.3 | 1.7725 / 49.6 | element 2 |
| 6 | -19.0539 | d6 | air |  |
| 7 | -27.7782 | 1 | 1.8061 / 40.92 | element 3 |
| 8 | 5.9968 | 0.7 | air | asphere |
| 9 | 8.0742 | 2.3 | 1.7552 / 27.51 | element 4 |
| 10 | -358.1053 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.46 | 2.5 | 1.7432 / 49.34 | element 5, asphere |
| 13 | -116.759 | 0.15 | air | asphere |
| 14 | 8.806 | 3 | 1.60311 / 60.64 | element 6 |
| 15 | -40 | 0.7 | 1.84666 / 23.78 | element 7 |
| 16 | 4.6054 | d16 | air |  |
| 17 | 6.7337 | 1.97 | 1.6935 / 53.21 | element 8, asphere |
| 18 | 14.182 | d18 | air |  |
| 19 | infinity | 1.9 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.3596 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -2.7926E-04 | -5.5281E-06 | -3.0031E-07 |
| 12 | 0 | -1.0549E-04 | -1.1474E-06 | -5.2653E-08 |
| 13 | 0 | -4.5663E-05 | 6.3255E-06 | -3.7416E-07 |
| 17 | 0 | -3.469E-04 | 2.1996E-06 | -1.8422E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00633 | mm | 0.024 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 10.39946 | mm | 0.0416 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 17.99885 | mm | 0.072 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
