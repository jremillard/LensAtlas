# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.38 to 5.07

- lens: US7477455B2/example-6
- source: US7477455B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.38 to 5.07
- half_field_deg: 39.955 to 8.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to 24.29 mm at
f/3.38 to 5.07, with a half field of 39.955 to 8.73 degrees. The table gives 3 positions.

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
| 1 | 5.06 | 3.38 | 39.955 | 0.41 | 11.87 | 2.67 | 2.71 |
| 2 | 12 | 4.79 | 17.575 | 5.36 | 4.62 | 7.63 | 3 |
| 3 | 24.29 | 5.07 | 8.73 | 13.56 | 1.05 | 8.74 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.788 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 34.386 | 0.1 | air |  |
| 3 | 23.201 | 3.41 | 1.76802 / 49.24 | element 2 |
| 4 | -49.158 | d4 | air | asphere |
| 5 | -21.753 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 9.62 | 2.02 | air | asphere |
| 7 | 42.979 | 0.63 | 1.883 / 40.76 | element 4 |
| 8 | 9.788 | 0.91 | air |  |
| 9 | 12.27 | 2.18 | 1.94595 / 17.98 | element 5 |
| 10 | 63.385 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 4.617 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -16.133 | 0.1 | air | asphere |
| 14 | 5.522 | 1.35 | 1.59201 / 67.02 | element 7 |
| 15 | 17.954 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.267 | d16 | air |  |
| 17 | 18.1 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -26.349 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.93103E-05 | 1.41326E-08 | -5.09331E-10 | 2.67785E-12 |
| 5 | 0 | 3.86656E-04 | -6.54797E-06 | 8.50232E-08 | -5.5353E-10 |
| 6 | 0 | 9.95603E-05 | 1.3768E-05 | -7.49819E-07 | 1.28491E-08 |
| 12 | 0 | -5.45858E-04 | 1.22379E-05 | 7.59866E-06 | 5.06411E-08 |
| 13 | 0 | 1.54261E-03 | 5.46849E-05 | 2.16842E-05 | -6.63966E-07 |
| 17 | 0 | 1.37155E-05 | 2.01903E-05 | -7.86764E-07 | 1.23711E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
