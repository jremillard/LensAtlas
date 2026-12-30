# Zoom lens, 12 elements, 5.07 to 17.4 mm, f/3.6 to 5

- lens: US7684122B2/example-5
- source: US7684122B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.4
- f_number: 3.6 to 5
- half_field_deg: 40.035 to 12.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system using the same".
It has 12 elements and 6 aspheric surfaces. The focal length is 5.07 to 17.4 mm at f/3.6 to 5, with
a half field of 40.035 to 12.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.6 | 40.035 | 0.6 | 10.36 | 6.08 | 1.51 |
| 2 | 9.4 | 4.2 | 21.945 | 6.48 | 4.48 | 4.2 | 3.39 |
| 3 | 17.4 | 5 | 12.12 | 10.46 | 0.5 | 2.05 | 5.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 235.816 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 11.909 | 0.1 | 1.63494 / 23.22 | element 2, asphere |
| 3 | 11.778 | 1.84 | air |  |
| 4 | infinity | 8.4 | 1.90366 / 31.31 |  |
| 5 | infinity | 0.3 | air |  |
| 6 | 13.202 | 2.61 | 1.80139 / 45.45 | element 3, asphere |
| 7 | -31.571 | d7 | air | asphere |
| 8 | 262.366 | 0.5 | 1.883 / 40.76 | element 4 |
| 9 | 7.42 | 1.2 | air |  |
| 10 | -14.068 | 0.45 | 1.883 / 40.76 | element 5 |
| 11 | 8.001 | 1.25 | 1.92286 / 20.88 | element 6 |
| 12 | -83.756 | d12 | air |  |
| 13 | 9.09 | 1.55 | 1.6779 / 55.34 | element 7, asphere |
| 14 | -82.61 | 1 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 9.328 | 2.65 | 1.62299 / 58.12 | element 8, asphere |
| 17 | -6.373 | 0.54 | 1.92286 / 20.88 | element 9 |
| 18 | -11.361 | d18 | air |  |
| 19 | -26.951 | 0.5 | 2.0033 / 28.27 | element 10 |
| 20 | 4.534 | 3.37 | 1.51633 / 64.14 | element 11 |
| 21 | 237.231 | 0.93 | air |  |
| 22 | 12.843 | 1.79 | 1.84666 / 23.78 | element 12 |
| 23 | 31.743 | 3.19 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.23512E-04 | -4.41841E-06 | 3.03797E-08 | -9.33953E-10 |
| 6 | 0 | -1.72818E-05 | -2.60801E-06 | 5.02193E-08 | -9.33953E-10 |
| 7 | 0 | 7.80624E-05 | -2.76628E-06 | 5.81944E-08 | -9.20345E-10 |
| 13 | 0 | -9.9367E-05 | -7.03744E-05 | 1.45518E-05 | -8.56945E-07 |
| 14 | 0 | 1.29919E-04 | -8.3734E-05 | 1.79486E-05 | -1.09991E-06 |
| 16 | 0 | -3.02414E-04 | -2.41845E-05 | 3.70554E-06 | -1.8304E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
