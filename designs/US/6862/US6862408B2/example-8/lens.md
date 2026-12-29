# Zoom lens, 4 elements, 4.602 to 13.499 mm, f/3.18 to 4.9

- lens: US6862408B2/example-8
- source: US6862408B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.602 to 13.499
- f_number: 3.18 to 4.9
- half_field_deg: 39.3 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 4 elements and 8
aspheric surfaces. The focal length is 4.602 to 13.499 mm at f/3.18 to 4.9, with a half field of
39.3 to 14.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 4.602 | 3.18 | 39.3 | 18.24 | 6.93 |
| 2 | 8 | 3.83 | 24.2 | 7.64 | 9.42 |
| 3 | 13.499 | 4.9 | 14.9 | 1.8 | 13.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -728766774.65 | 1.2 | 1.79952 / 42.22 | element 1, asphere |
| 2 | 5.056 | 1.98 | air | asphere |
| 3 | 5.667 | 1.7 | 1.82114 / 24.06 | element 2, asphere |
| 4 | 9.397 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 3.929 | 2.93 | 1.497 / 81.54 | element 3, asphere |
| 7 | -9.956 | 0.1 | air | asphere |
| 8 | 405054.351 | 0.8 | 1.82114 / 24.06 | element 4, asphere |
| 9 | 9.89 | d9 | air | asphere |
| 10 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1 | 9.943E-04 | -1.78716E-05 | 1.02248E-07 | 9.42736E-14 |
| 2 | -0.354 | -1.03647E-09 | 4.10242E-05 | -1.41162E-06 | 8.3075E-14 |
| 3 | -1.944 | 2.28074E-05 | 2.40815E-11 | 3.19088E-10 | -1.9926E-12 |
| 4 | -0.002 | -5.04587E-04 | -8.52842E-06 | -6.20027E-12 | -8.50488E-13 |
| 6 | -0.816 | 2.77495E-08 | 1.01467E-07 | -1.01668E-05 | 5.38886E-08 |
| 7 | 0.001 | 2.30715E-03 | -7.18727E-04 | 6.6289E-05 | -2.13592E-06 |
| 8 | -9001285239.73 | 8.43472E-03 | -8.10855E-04 | 5.82965E-05 | -8.91948E-07 |
| 9 | -0.031 | 1.02466E-02 | -2.25829E-08 | 3.60456E-09 | 5.29958E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.602 | mm | 0.0184 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 13.499 | mm | 0.054 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
