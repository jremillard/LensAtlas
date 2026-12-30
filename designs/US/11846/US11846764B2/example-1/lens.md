# Zoom lens, 16 elements, 33.612 to 64.079 mm, f/2

- lens: US11846764B2/example-1
- source: US11846764B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.612 to 64.079
- f_number: 2
- half_field_deg: 22.9 to 12.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens, imaging optical device, and digital
apparatus". It has 16 elements and 4 aspheric surfaces. The focal length is 33.612 to 64.079 mm at
f/2, with a half field of 22.9 to 12.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.612 | 2 | 22.902 | 1.818 | 17.9 | 29.229 | 3.282 | 14.205 |
| 2 | 45.956 | 2 | 17.171 | 20.293 | 9.949 | 15.892 | 4.812 | 15.487 |
| 3 | 64.079 | 2 | 12.495 | 34.481 | 3.572 | 1.895 | 6.166 | 20.318 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.171 | 8.748 | 1.62041 / 60.34 | element 1 |
| 2 | -956.66 | d2 | air |  |
| 3 | 882.848 | 2.232 | 1.66672 / 48.32 | element 2 |
| 4 | 33.137 | 8.621 | air |  |
| 5 | -141.452 | 1.983 | 1.69895 / 30.05 | element 3 |
| 6 | 36.415 | 6.011 | 2.001 / 29.13 | element 4 |
| 7 | 136.441 | d7 | air |  |
| 8 | 191.669 | 1.851 | 1.48749 / 70.44 | element 5 |
| 9 | 46.727 | 4.834 | 1.84666 / 23.78 | element 6 |
| 10 | 222.331 | d10 | air |  |
| 11 | 104.983 | 4.457 | 1.58313 / 59.46 | element 7, asphere |
| 12 | -206.547 | 3.513 | air | asphere |
| 13 | infinity | 6.172 | air | stop |
| 14 | -56.422 | 1.969 | 1.69895 / 30.05 | element 8 |
| 15 | 149.044 | 8.299 | 1.497 / 81.61 | element 9 |
| 16 | -59.584 | 0.197 | air |  |
| 17 | 134.537 | 9.381 | 1.59282 / 68.62 | element 10 |
| 18 | -57.519 | 0.197 | air |  |
| 19 | 53.262 | 2.101 | 1.801 / 34.97 | element 11 |
| 20 | 25.671 | 12.729 | 1.59282 / 68.62 | element 12 |
| 21 | -165.367 | d21 | air |  |
| 22 | 137.459 | 1.707 | 1.6935 / 53.2 | element 13, asphere |
| 23 | 24.234 | d23 | air | asphere |
| 24 | 58.504 | 7.7 | 2.001 / 29.13 | element 14 |
| 25 | -44.49 | 1.602 | 1.69895 / 30.05 | element 15 |
| 26 | 25.485 | 5.719 | 1.762 / 40.1 | element 16 |
| 27 | 72.462 | 23.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.0939E-06 | -4.0798E-09 | -1.5073E-11 | -6.8663E-15 |
| 12 | 0 | 2.9141E-06 | -2.8724E-09 | -1.6453E-11 | 0 |
| 22 | 0 | -4.4947E-06 | 1.5426E-08 | -5.9265E-11 | 9.9749E-14 |
| 23 | 0 | -6.5436E-06 | 1.2698E-08 | -9.7184E-11 | 1.4562E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.612 | mm | 0.134 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.376 | mm | 0.0935 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 45.956 | mm | 0.184 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.376 | mm | 0.0935 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 64.079 | mm | 0.256 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.376 | mm | 0.0935 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
