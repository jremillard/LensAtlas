# Zoom lens, 10 elements, 5.04097 to 48.54712 mm, f/3.2977 to 6

- lens: US8149522B2/example-3
- source: US8149522B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04097 to 48.54712
- f_number: 3.2977 to 6
- half_field_deg: 39.7 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 9 aspheric surfaces. The focal length
is 5.04097 to 48.54712 mm at f/3.2977 to 6, with a half field of 39.7 to 4.4 degrees. The table
gives 3 positions.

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
| 1 | 5.04097 | 3.2977 | 39.7 | 0.3 | 15.15013 | 2.13292 | 4.82418 |
| 2 | 15.58821 | 5.1712 | 13.3 | 9.30126 | 8.09116 | 11.82711 | 3.68351 |
| 3 | 48.54712 | 6 | 4.4 | 18.91884 | 1.62894 | 15.42319 | 3.09856 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.5925 | 4 | 1.72916 / 54.68 | element 1 |
| 2 | -30.601 | 0.2 | 1.5254 / 51.81 | element 2 |
| 3 | -28.7172 | 0.1 | 1.63387 / 23.38 | element 3, asphere |
| 4 | -177.0432 | d4 | air | asphere |
| 5 | 124.9393 | 0.8 | 1.85135 / 40.1 | element 4, asphere |
| 6 | 6.5898 | 2.7747 | air | asphere |
| 7 | -83.152 | 1.7176 | 1.94595 / 17.98 | element 5 |
| 8 | -12.7647 | 0.7 | 1.7432 / 49.34 | element 6 |
| 9 | 54.0262 | d9 | air | asphere |
| 10 | infinity | 0 | air | stop |
| 11 | 4.4837 | 2.5441 | 1.59201 / 67.02 | element 7, asphere |
| 12 | -30.7701 | 0.101 | air | asphere |
| 13 | 7.861 | 1.428 | 1.497 / 81.54 | element 8 |
| 14 | -9.2372 | 0.42 | 1.62004 / 36.26 | element 9 |
| 15 | 3.4521 | d15 | air |  |
| 16 | 22.7893 | 2.3677 | 1.53071 / 55.69 | element 10, asphere |
| 17 | -13.6916 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.3127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -0.0016 | 4.2901E-05 | 1.2508E-07 | -1.9714E-09 | 0 | 0 | 0 |
| 4 | 0 | 1.6095E-05 | 3.206E-08 | -3.4634E-10 | 9.7277E-13 | -1.459E-14 | 0 |
| 5 | 0 | -1.3849E-04 | -1.3476E-07 | 1.5487E-08 | -1.411E-10 | 0 | 0 |
| 6 | 0 | 7.6298E-05 | 2.9686E-06 | 1.1996E-07 | -1.8781E-08 | 0 | 0 |
| 9 | 0 | -3.8339E-04 | -6.5852E-06 | 4.9468E-07 | -1.1383E-08 | 1.872E-10 | 0 |
| 11 | 0 | -4.2168E-04 | 2.8782E-04 | -1.0758E-04 | 2.0092E-05 | -1.2693E-06 | 0 |
| 12 | 0 | 1.4382E-03 | 5.7157E-04 | -2.5981E-04 | 6.2688E-05 | -5.0861E-06 | 0 |
| 16 | 0 | -5.1496E-05 | 2.3163E-06 | 0 | 0 | 2.6933E-10 | 0 |
| 17 | 0 | 0 | 0 | 0 | 5.8498E-09 | 0 | 2.016E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04097 | mm | 0.0202 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.31272 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.7 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.58821 | mm | 0.0624 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.33156 | mm | 0.00779 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 48.54712 | mm | 0.194 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.24992 | mm | 0.0243 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
