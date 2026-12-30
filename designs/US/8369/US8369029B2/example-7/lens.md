# Miniature camera lens, 5 elements, 4.42 mm, f/2.80

- lens: US8369029B2/example-7
- source: US8369029B2
- example: Example 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.42
- f_number: 2.80
- half_field_deg: 33.0
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.42 mm at f/2.80, with a
half field of 33.0 degrees. The table gives it focused at infinity and at 1 near distance.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 |
|---|---|---|
| 1 | infinity | 0.135 |
| 2 | 100 | 0.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.189 | air | stop |
| 2 | 1.689732 | 0.574 | 1.544 / 55.9 | element 1, asphere |
| 3 | -47.619048 | d3 | air | asphere |
| 4 | 21.556835 | 0.28 | 1.650 / 21.4 | element 2, asphere |
| 5 | 3.187194 | 0.601 | air | asphere |
| 6 | -17.583238 | 0.314 | 1.650 / 21.4 | element 3, asphere |
| 7 | -28.169014 | 0.171 | air | asphere |
| 8 | -2.894555 | 0.686 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.260456 | 0.501 | air | asphere |
| 10 | -7.304873 | 0.715 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.280392 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.53308E+00 | 2.06148E-01 | -1.91213E-01 | 2.63242E-01 | -2.55248E-01 | 1.83468E-01 | -7.31289E-02 |
| 3 | -1E+00 | 2.74212E-02 | 6.94816E-02 | -2.74827E-01 | 3.58838E-01 | 7.35091E-02 | -2.61129E-01 |
| 4 | 0 | 1.30122E-02 | -9.5212E-02 | 3.21976E-01 | -8.67584E-01 | 1.3064E+00 | -7.33729E-01 |
| 5 | 6.32965E+00 | -3.22501E-02 | -6.2847E-02 | 1.28601E-01 | -2.9761E-01 | 4.00192E-01 | -2.02522E-01 |
| 6 | 0 | -1.1497E-01 | -1.90411E-01 | 3.8894E-01 | -4.36917E-01 | 1.92452E-01 | 0 |
| 7 | 0 | -7.91341E-02 | -1.18855E-01 | 1.27893E-01 | -5.73662E-02 | 1.94791E-02 | 0 |
| 8 | 3.56937E+00 | 5.87036E-02 | 3.43164E-02 | -2.14235E-01 | 3.10955E-01 | -1.68896E-01 | 3.35709E-02 |
| 9 | -4.27834E+00 | -1.01422E-01 | 1.30526E-01 | -1.14388E-01 | 6.731E-02 | -1.75267E-02 | 1.40333E-03 |
| 10 | -2.19038E+01 | -9.83303E-03 | -2.94863E-02 | 1.21306E-02 | -7.96586E-04 | -2.0746E-04 | 2.49026E-05 |
| 11 | -9.19797E+00 | -4.71523E-02 | 1.26155E-02 | -5.81578E-03 | 1.54951E-03 | -2.08263E-04 | 1.12703E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42 | mm | 0.0177 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 4.30 | mm | 0.0172 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The first lens element moves for focusing. The table gives the two printed settings, an object at
  infinity and one at 100 mm. An earlier version of this file had the space of the near setting with
  an object at infinity, and 1 taken off the conic constants to bring the rays together. With both
  as printed the rays meet within a few micrometers.
