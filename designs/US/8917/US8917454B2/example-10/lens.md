# Zoom lens, 4 elements, 6.93 to 19.61 mm, f/4.04 to 6.4

- lens: US8917454B2/example-10
- source: US8917454B2
- example: Example 10, TABLE-US-00028 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.93 to 19.61
- f_number: 4.04 to 6.4
- half_field_deg: 31.75 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 4
elements and 7 aspheric surfaces. The focal length is 6.93 to 19.61 mm at f/4.04 to 6.4, with a half
field of 31.75 to 11.55 degrees. The table gives 2 positions.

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
| 1 | 6.93 | 4.04 | 31.75 | 17.6 | 5.65 |
| 2 | 19.61 | 6.4 | 11.555 | 2.11 | 15.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.8403 | 1.1 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6 | 2.4 | air | asphere |
| 3 | 6.7668 | 1.67 | 1.63355 / 23.6 | element 2, asphere |
| 4 | 8.3088 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.6005 | 3.2 | 1.53389 / 56 | element 3, asphere |
| 7 | -9.6914 | 0.3 | air |  |
| 8 | -5.5986 | 1.2 | 1.63355 / 23.6 | element 4, asphere |
| 9 | -13.3968 | d9 | air | asphere |
| 10 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 11 | infinity | 7.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.7725813 | 5.4159306E-04 | 1.7339757E-03 | -6.099802E-04 | 1.7556422E-04 | -2.8809775E-05 | -1.2776605E-07 | 5.5496331E-07 |
| 2 | -0.6871416 | 7.8141215E-04 | 2.08885E-03 | -3.7479974E-04 | 6.4412063E-05 | 1.4662583E-05 | -4.2093739E-07 | -6.3369868E-07 |
| 3 | -2.5138605 | 8.5908337E-04 | -4.9829717E-04 | 1.2280215E-04 | 8.6042905E-05 | -1.8449952E-05 | -9.8939927E-07 | -1.6917489E-07 |
| 4 | -2.7838278 | 1.2437535E-03 | -2.0851099E-03 | 7.7002748E-04 | -3.3813418E-05 | -3.8604711E-05 | 7.804635E-07 | 9.3036441E-07 |
| 6 | -6.4012413 | 4.0581539E-04 | 3.823821E-03 | 8.4014951E-05 | -2.1893976E-04 | -3.4424136E-05 | 1.459622E-05 | 7.3258615E-07 |
| 8 | -11 | 1.599391E-04 | -3.8040535E-03 | 1.8994052E-03 | 1.3481431E-04 | -4.0237313E-05 | -2.2254511E-05 | 1.7881481E-06 |
| 9 | -3.9559578 | 9.6002711E-05 | 4.4490487E-03 | 6.3490152E-04 | -1.648775E-04 | 7.4347882E-06 | 6.4436512E-06 | 4.4774375E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -7.1751615E-09 | -1.0151605E-08 | 7.419975E-10 |
| 2 | -1.8019174E-08 | 5.9897772E-09 | 9.2005092E-10 |
| 3 | 9.180531E-09 | 3.4082925E-09 | 1.0929858E-09 |
| 4 | 8.2650992E-09 | -9.093486E-09 | -3.7721171E-10 |
| 6 | -4.339522E-07 | 0 | 0 |
| 8 | 9.5453392E-07 | 0 | 0 |
| 9 | -1.2626079E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.93 | mm | 0.0277 | printed | TABLE-US-00028 or the text next to it |
| f_2 | focal length | position 2 | 19.61 | mm | 0.0784 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
