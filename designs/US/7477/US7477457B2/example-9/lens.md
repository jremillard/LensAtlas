# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.11 to 4.93

- lens: US7477457B2/example-9
- source: US7477457B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.11 to 4.93
- half_field_deg: 40.065 to 8.805
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.11 to 4.93, with a half field of 40.065 to 8.805 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.11 | 40.065 | 0.72 | 10.94 | 2.76 | 2.86 |
| 2 | 12.01 | 4.45 | 17.595 | 5.33 | 3.89 | 8.08 | 3.05 |
| 3 | 24.29 | 4.93 | 8.805 | 13.27 | 0.69 | 10.07 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.524 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 15.99 | 0.25 | air |  |
| 3 | 18.038 | 3.04 | 1.804 / 46.57 | element 2 |
| 4 | 1821.002 | d4 | air |  |
| 5 | -46.956 | 0.79 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 5.863 | 2.76 | air | asphere |
| 7 | -178.037 | 1.9 | 1.92286 / 18.9 | element 4 |
| 8 | -14.34 | 0.67 | 1.8061 / 40.92 | element 5 |
| 9 | -72.767 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 5.47 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -11.162 | 0.1 | air | asphere |
| 13 | 5.576 | 1.36 | 1.59201 / 67.02 | element 7 |
| 14 | 13.756 | 0.8 | 2.00069 / 25.46 | element 8 |
| 15 | 3.493 | d15 | air |  |
| 16 | 19.52 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -27.248 | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 4.725 | 2.34682E-04 | -7.08038E-06 | 1.2539E-07 | -9.36786E-10 |
| 6 | 4.725 | 1.52904E-04 | 2.55798E-05 | -1.41637E-06 | 2.87416E-08 |
| 9 | 4.725 | -2.74195E-04 | -1.46147E-06 | -1.44866E-07 | 4.78449E-07 |
| 11 | 0 | -9.07011E-04 | 6.109E-06 | -3.38866E-06 | 4.78449E-07 |
| 12 | 0 | 5.63212E-04 | 2.36073E-05 | -6.03623E-06 | 8.0828E-07 |
| 16 | 0 | 1.27541E-05 | 1.11474E-05 | -3.87618E-07 | 6.24145E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
