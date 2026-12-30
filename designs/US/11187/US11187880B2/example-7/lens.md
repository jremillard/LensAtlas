# Zoom lens, 17 elements, 13.523 to 31.838 mm, f/2.2

- lens: US11187880B2/example-7
- source: US11187880B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.523 to 31.838
- f_number: 2.2
- half_field_deg: 46.4 to 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image pickup optical device, and
digital apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 13.523 to 31.838
mm at f/2.2, with a half field of 46.4 to 24.04 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.523 | 2.2 | 46.4 | 0.788 | 30.086 | 15.901 | 3.282 | 4.062 |
| 2 | 20.743 | 2.2 | 34.394 | 14.776 | 12.294 | 7.36 | 11.534 | 5.231 |
| 3 | 31.838 | 2.2 | 24.037 | 33.139 | 2.144 | 2.012 | 20.825 | 9.886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.013 | 7.289 | 1.62299 / 58.12 | element 1 |
| 2 | 224.099 | d2 | air |  |
| 3 | 112.669 | 3.02 | 1.834 / 37.16 | element 2 |
| 4 | 24.73 | 11.606 | air |  |
| 5 | 224.633 | 2.626 | 1.5827 / 59.34 | element 3, asphere |
| 6 | 31.88 | 9.311 | air | asphere |
| 7 | -51.655 | 1.983 | 1.497 / 81.61 | element 4 |
| 8 | 53.348 | 6.079 | 2.001 / 29.13 | element 5 |
| 9 | infinity | d9 | air |  |
| 10 | 110.989 | 1.72 | 1.48749 / 70.44 | element 6 |
| 11 | 42.777 | 4.565 | 1.801 / 34.97 | element 7 |
| 12 | 129.407 | d12 | air |  |
| 13 | 92.909 | 4.571 | 1.58313 / 59.46 | element 8, asphere |
| 14 | -168.064 | 3.661 | air | asphere |
| 15 | infinity | 5.208 | air | stop |
| 16 | -86.1 | 1.969 | 1.72047 / 34.71 | element 9 |
| 17 | 60.978 | 10.476 | 1.48749 / 70.44 | element 10 |
| 18 | -60.978 | 0.197 | air |  |
| 19 | 84.935 | 12.129 | 1.497 / 81.61 | element 11 |
| 20 | -46.469 | 0.197 | air |  |
| 21 | 54.811 | 2.101 | 1.801 / 34.97 | element 12 |
| 22 | 23.483 | 12.92 | 1.59282 / 68.62 | element 13 |
| 23 | infinity | d23 | air |  |
| 24 | 259.112 | 1.26 | 1.762 / 40.1 | element 14 |
| 25 | 17.512 | 3.836 | 1.80518 / 25.46 | element 15 |
| 26 | 27.369 | d26 | air |  |
| 27 | 29.954 | 11.737 | 1.497 / 81.61 | element 16 |
| 28 | -29.954 | 0.799 | air |  |
| 29 | -95.537 | 1.838 | 1.8061 / 40.73 | element 17, asphere |
| 30 | -1312.991 | 19.85 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 1.2336E-05 | -5.7597E-08 | 1.6342E-10 | -2.8199E-13 | 1.9851E-16 |
| 6 | 0 | 6.5003E-06 | -7.1854E-08 | 2.0376E-10 | -4.2318E-13 | 3.5547E-16 |
| 13 | 0 | -3.026E-06 | -1.4432E-09 | 3.0013E-12 | -4.6809E-15 | 0 |
| 14 | 0 | 3.428E-06 | 5.5269E-10 | 3.3978E-12 | 0 | 0 |
| 29 | 0 | -4.5744E-05 | 8.065E-08 | 8.586E-11 | -7.2196E-13 | 0 |
| 30 | 0 | -3.6175E-05 | 1.0279E-07 | -1.1269E-11 | -4.3564E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.523 | mm | 0.0541 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.85 | mm | 0.0794 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 20.743 | mm | 0.083 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.85 | mm | 0.0794 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 31.838 | mm | 0.127 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.85 | mm | 0.0794 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
