# Zoom lens, 12 elements, 5.07 to 24.36 mm, f/3.57 to 5.1

- lens: US7593168B2/example-1
- source: US7593168B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 24.36
- f_number: 3.57 to 5.1
- half_field_deg: 40.945 to 9.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 12 elements and 7 aspheric surfaces. The focal length is 5.07 to 24.36 mm at f/3.57 to
5.1, with a half field of 40.945 to 9.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.57 | 40.945 | 0.62 | 9.22 | 5.48 | 1.2 | 1.5 | 6.2 |
| 2 | 11.09 | 3.98 | 18.75 | 5.85 | 3.99 | 2.95 | 3.73 | 2.87 | 4.85 |
| 3 | 24.36 | 5.1 | 9.14 | 9.34 | 0.5 | 2 | 4.67 | 7.13 | 0.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -255.695 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 12.002 | 2.11 | air |  |
| 3 | infinity | 11 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 37.472 | 2.5 | 1.58913 / 61.25 | element 2, asphere |
| 6 | -17.743 | 0.1 | air | asphere |
| 7 | 16.458 | 2.28 | 1.603 / 65.44 | element 3 |
| 8 | -65.216 | d8 | air |  |
| 9 | -31.587 | 0.5 | 1.883 / 40.76 | element 4 |
| 10 | 10.789 | 0.5 | air |  |
| 11 | 56.301 | 1.78 | 1.92286 / 20.88 | element 5 |
| 12 | -9.569 | 0.5 | 1.864 / 40.6 | element 6 |
| 13 | 13.195 | d13 | air | asphere |
| 14 | 9.664 | 1.7 | 1.77377 / 47.17 | element 7, asphere |
| 15 | 68.098 | 0.9 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 17.931 | 2.39 | 1.7725 / 49.6 | element 8 |
| 18 | -7.812 | 0.5 | 1.84666 / 23.78 | element 9 |
| 19 | -21.3 | d19 | air |  |
| 20 | 10.715 | 1.93 | 1.618 / 63.33 | element 10 |
| 21 | -14.315 | 0.48 | 1.90366 / 31.31 | element 11 |
| 22 | 5.573 | d22 | air |  |
| 23 | 71.568 | 2.49 | 1.58913 / 61.25 | element 12, asphere |
| 24 | -8.462 | d24 | air | asphere |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.53167E-05 | 6.73299E-08 | -1.48711E-08 | 3.66378E-10 |
| 6 | 0 | -5.25033E-06 | 2.18132E-08 | -1.66552E-08 | 3.55386E-10 |
| 13 | 0 | -3.3084E-04 | 7.90045E-06 | -5.61066E-07 | 0 |
| 14 | 0 | 7.80751E-04 | 4.28306E-05 | -1.36643E-06 | 1.90915E-07 |
| 15 | 0 | 1.19333E-03 | 5.88925E-05 | -2.63057E-06 | 4.53565E-07 |
| 23 | 0 | 3.41413E-05 | 5.09238E-06 | 5.29029E-07 | -3.81169E-08 |
| 24 | 0 | 1.32425E-04 | -1.33316E-06 | -3.82571E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.09 | mm | 0.0444 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 24.36 | mm | 0.0974 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
