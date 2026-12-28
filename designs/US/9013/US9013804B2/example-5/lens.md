# Zoom lens, 5 elements, 7.03 to 26.51 mm, f/4.23 to 7.61

- lens: US9013804B2/example-5
- source: US9013804B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.03 to 26.51
- f_number: 4.23 to 7.61
- half_field_deg: 32.59 to 8.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 7.03 to 26.51 mm at f/4.23 to 7.61, with a
half field of 32.59 to 8.69 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 7.03 | 4.23 | 32.59 | 26.06 | 2.99 |
| 2 | 26.51 | 7.61 | 8.69 | 1.51 | 20.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 667.9493 | 1.7 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.9189 | 2.63 | air | asphere |
| 3 | 13.0877 | 1.8 | 1.63355 / 23.6 | element 2 |
| 4 | 25.081 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.2673 | 2.95 | 1.53389 / 56 | element 3, asphere |
| 7 | -15.2975 | 0.15 | air |  |
| 8 | -39.2059 | 1.5 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 13.2578 | 3.87 | air | asphere |
| 10 | -9.4558 | 1.34 | 1.53389 / 56 | element 5, asphere |
| 11 | -7.9513 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 9.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.6458977 | 2.8142145E-03 | -7.2552861E-04 | 1.7358227E-04 | 2.7645409E-05 | -1.6170186E-05 | -1.5964432E-06 | 7.3680175E-07 |
| 2 | -0.0680688 | 4.4127578E-04 | 2.0982359E-03 | -1.1062131E-03 | 4.0232515E-04 | -7.2077902E-05 | -2.3499994E-06 | 8.5730493E-07 |
| 4 | -1.2414049 | 4.55234E-04 | -1.3527207E-03 | 5.978506E-04 | -1.3070151E-04 | -1.5575544E-06 | 3.9794835E-06 | -2.1469406E-08 |
| 6 | -6.0081934 | -3.1925737E-04 | 3.9192479E-03 | -1.1881014E-03 | 2.7832126E-04 | 3.2414928E-05 | -8.8720642E-06 | -1.1316509E-05 |
| 8 | -0.1803562 | -3.8724044E-04 | 1.345715E-04 | 1.0055061E-03 | -4.2358042E-04 | -1.3184506E-04 | 1.2644299E-05 | 3.8609265E-05 |
| 9 | -1.7906543 | -7.5996411E-04 | 2.1507398E-03 | 5.0465063E-04 | -4.9267245E-04 | -4.9629881E-05 | 2.7168429E-05 | 1.8777243E-05 |
| 10 | -2.4239776 | 8.7753915E-04 | -9.2007017E-04 | 1.2758839E-04 | -1.7949389E-05 | -2.3400204E-05 | -1.0941685E-05 | -2.0145669E-06 |
| 11 | -2.9843878 | 1.8519228E-03 | -1.68176E-03 | 2.3937996E-04 | -8.3240926E-06 | -2.0415758E-05 | -4.9029563E-06 | 1.6140442E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 2.4135653E-08 | -1.733747E-08 | 1.0664384E-09 |
| 2 | 7.0838348E-08 | 1.9148783E-08 | -4.6716157E-09 |
| 4 | -4.393154E-08 | -1.2595477E-08 | 1.8653649E-09 |
| 6 | 2.7056914E-06 | 0 | 0 |
| 8 | -7.8246098E-06 | 0 | 0 |
| 9 | -2.338301E-06 | 0 | 0 |
| 10 | 4.8954667E-06 | 0 | 0 |
| 11 | 1.4731184E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.03 | mm | 0.0281 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 26.51 | mm | 0.106 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
