# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.11 to 4.91

- lens: US7477457B2/example-7
- source: US7477457B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.11 to 4.91
- half_field_deg: 40.09 to 8.805
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.11 to 4.91, with a half field of 40.09 to 8.805 degrees. The table gives 3
positions.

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
| 1 | 5.06 | 3.11 | 40.09 | 0.72 | 10.75 | 2.76 | 2.86 |
| 2 | 12.01 | 4.57 | 17.735 | 4.59 | 3.7 | 8.58 | 3.06 |
| 3 | 24.29 | 4.91 | 8.805 | 13.25 | 0.68 | 9.98 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.679 | 0.81 | 1.94595 / 17.98 | element 1 |
| 2 | 16.309 | 0.2 | air |  |
| 3 | 17.975 | 3.03 | 1.883 / 40.76 | element 2 |
| 4 | 652.312 | d4 | air |  |
| 5 | -57.513 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 6 | 6.169 | 2.64 | air | asphere |
| 7 | -172.005 | 1.92 | 2.10227 / 17.1 | element 4 |
| 8 | -18.412 | 0.11 | air |  |
| 9 | -15.586 | 0.8 | 1.883 / 40.76 | element 5 |
| 10 | -47.805 | d10 | air | asphere |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.447 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -10.9 | 0.1 | air | asphere |
| 14 | 5.577 | 1.35 | 1.59201 / 67.02 | element 7 |
| 15 | 13.324 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.452 | d16 | air |  |
| 17 | 19.617 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -26.823 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.08796E-04 | -7.65961E-06 | 1.42959E-07 | -1.03287E-09 |
| 6 | 0 | 9.25739E-05 | 2.37928E-05 | -1.56581E-06 | 2.3377E-08 |
| 10 | 13.662 | -2.04807E-04 | -2.93679E-06 | 7.51268E-08 | 0 |
| 12 | 0 | -9.47047E-04 | -9.73137E-06 | -9.44664E-07 | 0 |
| 13 | 0 | 5.55221E-04 | -3.1666E-06 | -3.51784E-07 | 2.04855E-07 |
| 17 | 0 | 2.11262E-05 | 1.081E-05 | -3.55468E-07 | 5.58942E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
