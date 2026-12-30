# Zoom lens, 8 elements, 5.06 to 24.27 mm, f/3.37 to 4.99

- lens: US7675690B2/example-9
- source: US7675690B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.27
- f_number: 3.37 to 4.99
- half_field_deg: 40.585 to 8.715
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.27 mm at f/3.37 to 4.99. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.37 | 40.585 | 0.67 | 12.76 | 2.81 | 2.67 |
| 2 | 11.89 | 4.92 | 17.97 | 4.57 | 4.53 | 8.3 | 3.09 |
| 3 | 24.27 | 4.99 | 8.715 | 15.91 | 1.15 | 8.66 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.053 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 36.64 | 0.1 | air |  |
| 3 | 23.602 | 2.72 | 1.76802 / 49.24 | element 2 |
| 4 | -61.57 | d4 | air | asphere |
| 5 | -18.955 | 0.84 | 1.816 / 46.62 | element 3, asphere |
| 6 | 6.082 | 2.15 | air | asphere |
| 7 | 15.037 | 1.72 | 2.10227 / 17.1 | element 4 |
| 8 | 42 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 4.594 | 2.61 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -14.782 | 0.1 | air | asphere |
| 12 | 7.013 | 1.29 | 1.6779 / 50.72 | element 6 |
| 13 | 35.08 | 0.8 | 2.00069 / 25.46 | element 7 |
| 14 | 3.735 | d14 | air |  |
| 15 | 14.317 | 2.07 | 1.7433 / 49.33 | element 8, asphere |
| 16 | -56.567 | d16 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.41315E-05 | 4.18374E-08 | -9.02777E-10 | 4.86502E-12 |
| 5 | 0.005 | 4.04887E-04 | -6.53532E-06 | 6.53892E-08 | -1.64331E-10 |
| 6 | -0.124 | -1.71542E-04 | 1.45171E-05 | -1.1757E-06 | 1.72357E-08 |
| 10 | -0.078 | -3.30111E-04 | 4.86037E-05 | 3.10752E-06 | 9.9837E-07 |
| 11 | 0 | 1.89564E-03 | 1.06499E-04 | 6.77189E-06 | 2.318E-06 |
| 15 | 0 | -7.77744E-05 | 1.98878E-05 | -7.24814E-07 | 9.65808E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 11.89 | mm | 0.0476 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 24.27 | mm | 0.0971 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
