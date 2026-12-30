# Zoom lens, 9 elements, 5.06 to 24.3 mm, f/3.36 to 5.05

- lens: US7477455B2/example-5
- source: US7477455B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.3
- f_number: 3.36 to 5.05
- half_field_deg: 39.79 to 8.715
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to 24.3 mm at f/3.36
to 5.05, with a half field of 39.79 to 8.715 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.36 | 39.79 | 0.43 | 11.99 | 2.66 | 2.71 |
| 2 | 12 | 4.76 | 17.495 | 5.33 | 4.58 | 7.64 | 3 |
| 3 | 24.3 | 5.05 | 8.715 | 13.57 | 0.93 | 8.73 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.788 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 34.783 | 0.1 | air |  |
| 3 | 22.85 | 3.33 | 1.76802 / 49.24 | element 2 |
| 4 | -53.24 | d4 | air | asphere |
| 5 | -24.829 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 12.385 | 1.9 | air | asphere |
| 7 | 317.724 | 0.63 | 1.883 / 40.76 | element 4 |
| 8 | 7.629 | 0.91 | air |  |
| 9 | 10.715 | 2.7 | 1.92286 / 20.88 | element 5 |
| 10 | 173.867 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 4.629 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -16.679 | 0.1 | air | asphere |
| 14 | 5.533 | 1.35 | 1.58913 / 61.14 | element 7 |
| 15 | 17.899 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.306 | d16 | air |  |
| 17 | 18.1 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -25.967 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.93208E-05 | -1.11693E-08 | -1.68839E-10 | 9.94445E-13 |
| 5 | 0 | 4.05289E-04 | -8.84007E-06 | 8.54036E-08 | -2.0454E-10 |
| 6 | 0 | 9.46895E-05 | 9.2099E-06 | -8.64039E-07 | 1.28491E-08 |
| 12 | 0 | -5.22276E-04 | 1.55432E-05 | 8.36001E-06 | 3.7432E-08 |
| 13 | 0 | 1.53945E-03 | 5.76387E-05 | 2.35812E-05 | -6.11313E-07 |
| 17 | 0 | 1.37155E-05 | 1.33248E-05 | -3.08849E-07 | 1.47288E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 24.3 | mm | 0.0972 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
