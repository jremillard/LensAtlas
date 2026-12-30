# Camera lens, 11 elements, 27.61 to 18.42 mm, f/3.61 to 7.09

- lens: US9897775B2/example-3
- source: US9897775B2
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 27.61 to 18.42
- f_number: 3.61 to 7.09
- half_field_deg: 26.32 to 36.56
- wavelength_um: 0.5876
- reading: program
- magnification: 0 to -1.2

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and imaging apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 27.61 to 18.42
mm at f/3.61 to 7.09, with a half field of 26.32 to 36.56 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 27.61 | 3.61 | 26.32 | infinity | 0 | 1.25 | 28.97 | 9.0 |
| 2 | 19.11 | 4.05 | 35.56 | 16.25 | -1 | 5.29 | 24.93 | 9 |
| 3 | 27.61 | 7.45 | 26.32 | 450 | -0.0613 | 1.25 | 28.97 | 10.7 |
| 4 | 18.42 | 7.09 | 36.56 | 12.26 | -1.2 | 5.77 | 24.45 | 10.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.574 | 0.5 | 1.58313 / 59.5 | element 1 |
| 2 | 9.415 | 3.6 | air | asphere |
| 3 | 44.653 | 1.8 | 1.84666 / 23.8 | element 2 |
| 4 | -44.653 | 3.13 | air |  |
| 5 | -9.69 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | -9.672 | 0.3 | air |  |
| 7 | -527.293 | 0.6 | 1.834 / 37.2 | element 4 |
| 8 | 24.934 | 6.67 | air |  |
| 9 | infinity | 1.9 | air |  |
| 10 | infinity | 1.43 | air | stop |
| 11 | 18.294 | 4.87 | 1.497 / 81.5 | element 5 |
| 12 | -18.294 | 2.82 | air |  |
| 13 | -13.196 | 0.65 | 1.91082 / 35.3 | element 6 |
| 14 | 266.505 | 0.15 | air |  |
| 15 | 28.12 | 4.54 | 1.497 / 81.5 | element 7 |
| 16 | -17.762 | 0.15 | air |  |
| 17 | 25.437 | 4.83 | 1.59201 / 67 | element 8, asphere |
| 18 | -18.308 | -0.26 | air | asphere |
| 19 | infinity | d19 | air |  |
| 20 | 74.011 | 1.39 | 2.1042 / 17 | element 9 |
| 21 | -98.534 | 0.4 | 1.85135 / 40.1 | element 10 |
| 22 | 12.832 | d22 | air | asphere |
| 23 | -19.041 | 2.8 | 1.48749 / 70.2 | element 11 |
| 24 | -17.213 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.86062E-05 | 1.79931E-07 | -2.65838E-08 | 3.72478E-10 |
| 17 | 0 | -5.66043E-05 | 7.56951E-09 | -2.54878E-09 | 3.04982E-11 |
| 18 | 0 | 8.23502E-05 | -1.27811E-07 | -1.13965E-09 | 3.33358E-11 |
| 22 | 0 | -2.20684E-06 | -3.39497E-09 | -8.55126E-10 | 6.21437E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.61 | mm | 0.11 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 19.11 | mm | 0.0764 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 27.61 | mm | 0.11 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 18.42 | mm | 0.0737 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent calls positions 2 to 4 "1st finite", "2nd finite" and "3rd finite" and prints no object
  distance. The distances and magnifications here are calculated from the printed image distance.
  They come out as -1, -0.06 and -1.2.
