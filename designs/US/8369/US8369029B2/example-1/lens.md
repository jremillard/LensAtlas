# Miniature camera lens, 5 elements, 4.29 mm, f/2.85

- lens: US8369029B2/example-1
- source: US8369029B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.29
- f_number: 2.85
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.29 mm at f/2.85, with a
half field of 33.5 degrees. The table gives it focused at infinity and at 1 near distance.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 |
|---|---|---|
| 1 | infinity | 0.203 |
| 2 | 100 | 0.282 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 2.036760 | 0.88 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.230740 | d3 | air | asphere |
| 4 | -7.757784 | 0.424 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.827075 | 0.16 | air | asphere |
| 6 | infinity | 0.128 | air |  |
| 7 | -100.000000 | 0.317 | 1.634 / 23.8 | element 3, asphere |
| 8 | -20.302263 | 0.197 | air | asphere |
| 9 | -2.646432 | 0.637 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.944067 | 0.374 | air | asphere |
| 11 | -4.355796 | 0.34 | 1.530 / 55.8 | element 5, asphere |
| 12 | 1.494423 | 0.8 | air | asphere |
| 13 | infinity | 0.2 | 1.516 / 64.1 | filter or cover glass |
| 14 | infinity | 0.443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.32208E+01 | 1.73171E-01 | -2.19962E-01 | 2.31412E-01 | -2.31084E-01 | 1.90139E-01 | -1.0242E-01 |
| 3 | -4.35934E+01 | -4.17399E-02 | 6.15343E-02 | -2.95688E-01 | 4.01471E-01 | -1.22296E-01 | -1.2386E-01 |
| 4 | -9E+01 | 3.7504E-02 | -9.53714E-02 | 2.67697E-01 | -8.6604E-01 | 1.38914E+00 | -8.14948E-01 |
| 5 | 1.57374E+01 | 5.58356E-02 | -7.10038E-02 | 1.06098E-01 | -3.15992E-01 | 3.92369E-01 | -1.66284E-01 |
| 7 | -9E+01 | -8.9223E-02 | -1.15769E-01 | 3.7466E-01 | -4.67083E-01 | 2.22744E-01 | 0 |
| 8 | -9E+01 | -8.03935E-02 | -9.63703E-02 | 1.41869E-01 | -5.78265E-02 | 2.00041E-02 | 0 |
| 9 | 2.74954E+00 | 4.79701E-02 | 5.49222E-02 | -2.11643E-01 | 3.0931E-01 | -1.70177E-01 | 3.34514E-02 |
| 10 | -3.41243E+00 | -6.85281E-02 | 1.29451E-01 | -1.14726E-01 | 6.66127E-02 | -1.78138E-02 | 1.3079E-03 |
| 11 | -6.18834E+01 | -2.15242E-02 | -2.74337E-02 | 1.24934E-02 | -7.70927E-04 | -2.15167E-04 | 1.96793E-05 |
| 12 | -1.0271E+01 | -6.10341E-02 | 1.57564E-02 | -5.48171E-03 | 1.42234E-03 | -2.24585E-04 | 1.54051E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.29 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 4.18 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The first lens element moves for focusing. The table gives the two printed settings, an object at
  infinity and one at 100 mm. An earlier version of this file had the space of the near setting with
  an object at infinity, and 1 taken off the conic constants to bring the rays together. With both
  as printed the rays meet within a few micrometers.
