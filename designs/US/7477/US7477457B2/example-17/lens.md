# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.14 to 4.9

- lens: US7477457B2/example-17
- source: US7477457B2
- example: Example 17, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.14 to 4.9
- half_field_deg: 40.09 to 8.795
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.14 to 4.9, with a half field of 40.09 to 8.795 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.14 | 40.09 | 0.73 | 10.7 | 0.29 | 2.76 | 2.86 |
| 2 | 12.01 | 4.56 | 17.7 | 4.26 | 3.25 | 0.58 | 7.98 | 3.05 |
| 3 | 24.29 | 4.9 | 8.795 | 13.29 | 0.68 | 0.46 | 9.63 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.005 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 15.73 | 0.18 | air |  |
| 3 | 16.798 | 3.12 | 1.883 / 40.76 | element 2 |
| 4 | 320.063 | d4 | air |  |
| 5 | -63.961 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 5.769 | 2.79 | air | asphere |
| 7 | -110.876 | 1.74 | 1.94595 / 17.98 | element 4 |
| 8 | -15.935 | 0.08 | air |  |
| 9 | -14.478 | 0.68 | 1.83481 / 42.71 | element 5 |
| 10 | -43.168 | d10 | air | asphere |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.627 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -9.958 | d13 | air | asphere |
| 14 | 6.057 | 1.36 | 1.59201 / 67.02 | element 7 |
| 15 | 18.994 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.702 | d16 | air |  |
| 17 | 16.931 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -33.088 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.20322E-04 | -8.0541E-06 | 1.50663E-07 | -1.08544E-09 |
| 6 | 0 | 1.19766E-04 | 2.71353E-05 | -1.79261E-06 | 2.50985E-08 |
| 10 | 4.763 | -2.60503E-04 | -1.2305E-06 | 2.35967E-08 | 0 |
| 12 | 0 | -9.80569E-04 | 1.94848E-05 | -5.98539E-06 | 6.24092E-07 |
| 13 | 0 | 5.74317E-04 | 3.99276E-05 | -1.14945E-05 | 1.22736E-06 |
| 17 | 0 | 8.72792E-07 | 1.10477E-05 | -3.5888E-07 | 5.71191E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
