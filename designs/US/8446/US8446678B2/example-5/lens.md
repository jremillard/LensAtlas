# Zoom lens, 14 elements, 6.053 to 29.958 mm, f/3.94 to 5.9

- lens: US8446678B2/example-5
- source: US8446678B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.053 to 29.958
- f_number: 3.94 to 5.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 14 elements and 9 aspheric surfaces. The focal
length is 6.053 to 29.958 mm at f/3.94 to 5.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d17 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05251 | 3.9438 | not given | 0.59715 | 8.86423 | 7.17325 | 3.54306 | 5.38194 |
| 2 | 13.53423 | 4.359 | not given | 5.39994 | 4.06909 | 4.71443 | 4.86863 | 6.51275 |
| 3 | 29.95844 | 5.9 | not given | 8.16582 | 1.29558 | 0.69992 | 13.89888 | 1.49945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.5979 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 10.3157 | 2 | air |  |
| 3 | infinity | 9.8 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 40.8381 | 0.1 | 1.63494 / 23.22 | element 2, asphere |
| 6 | 23.7933 | 2.4 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -30.1715 | 0.15 | air | asphere |
| 8 | 19.113 | 1.8 | 1.8061 / 40.92 | element 4 |
| 9 | -119.8394 | d9 | air |  |
| 10 | -34.9794 | 0.5 | 1.816 / 46.62 | element 5 |
| 11 | 10.9296 | 0.9 | air |  |
| 12 | -14.693 | 0.6 | 1.6935 / 53.21 | element 6, asphere |
| 13 | 8.7042 | 0.5 | 1.73 / 16.5 | element 7, asphere |
| 14 | 37.7922 | d14 | air | asphere |
| 15 | infinity | 0.7 | air | stop |
| 16 | 22.5727 | 1 | 1.58913 / 61.14 | element 8 |
| 17 | -41.7124 | d17 | air |  |
| 18 | 9.5707 | 2.5 | 1.83481 / 42.71 | element 9, asphere |
| 19 | -37.83 | 0.15 | air | asphere |
| 20 | 16.6509 | 1.6 | 1.6968 / 55.53 | element 10 |
| 21 | -18.929 | 0.5 | 2.00069 / 25.46 | element 11 |
| 22 | 8.3709 | d22 | air |  |
| 23 | 12.6634 | 1.6 | 1.5254 / 56.25 | element 12, asphere |
| 24 | -58.3642 | d24 | air |  |
| 25 | -7.6262 | 0.6 | 2.14352 / 17.77 | element 13 |
| 26 | -15.2919 | 2 | 1.51633 / 64.14 | element 14 |
| 27 | -7.0092 | 0.6 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.3194 | 5.2239E-05 | -3.8234E-06 | 6.466E-08 |
| 6 | 0.1028 | -9.5972E-05 | 1.0792E-05 | -2.9962E-07 |
| 7 | -0.0611 | 1.4691E-07 | -8.1251E-07 | -1.2322E-08 |
| 12 | -0.3278 | 9.7162E-04 | -1.2498E-04 | 5.4205E-06 |
| 13 | -1.0249 | 4.011E-04 | -1.7438E-06 | 0 |
| 14 | 2.51 | 7.0971E-04 | -8.9379E-05 | 4.293E-06 |
| 18 | -0.5992 | 3.9914E-05 | 2.4558E-05 | -1.1059E-06 |
| 19 | -0.7493 | 2.1838E-04 | 2.7442E-05 | -1.3651E-06 |
| 23 | -0.6951 | -1.8452E-05 | 1.1428E-05 | -3.9082E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05251 | mm | 0.0242 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.80002 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.53423 | mm | 0.0541 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79863 | mm | 0.00677 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 29.95844 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79966 | mm | 0.015 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
