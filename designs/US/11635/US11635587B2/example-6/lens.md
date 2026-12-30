# Miniature camera lens, 7 elements, 3.91 mm, f/1.55

- lens: US11635587B2/example-6
- source: US11635587B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 1.55
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
seven lenses of +--+0+, +--+-+-, +---+- or +--++- refractive powers". It has 7 elements and 14
aspheric surfaces. The focal length is 3.91 mm at f/1.55, with a half field of 38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.55 (focal length divided by entrance pupil diameter).
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.431 | air | stop |
| 2 | 1.8564 | 0.6989 | 1.544 / 55.86 | element 1, asphere |
| 3 | 5.9410 | 0.031 | air | asphere |
| 4 | 4.2834 | 0.2248 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.4881 | 0.39 | air | asphere |
| 6 | 16.5755 | 0.2527 | 1.671 / 19.24 | element 3, asphere |
| 7 | 8.4564 | 0.0704 | air | asphere |
| 8 | 10.1776 | 0.4871 | 1.535 / 55.66 | element 4, asphere |
| 9 | 9.5154 | 0.1891 | air | asphere |
| 10 | 3.0000 | 0.2637 | 1.614 / 25.58 | element 5, asphere |
| 11 | 3.1000 | 0.2218 | air | asphere |
| 12 | 2.7124 | 0.457 | 1.535 / 55.66 | element 6, asphere |
| 13 | -3.9099 | 0.3148 | air | asphere |
| 14 | 15.0000 | 0.3821 | 1.535 / 55.66 | element 7, asphere |
| 15 | 1.3010 | 0.25 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.5192 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.735334E-03 | -3.444868E-04 | 3.827549E-03 | -7.766692E-03 | 2.181187E-03 | 4.846827E-04 | -7.275807E-04 | 0 | 0 |
| 3 | 0 | -9.140203E-02 | 1.946475E-02 | -2.974838E-02 | 1.604361E-01 | -2.133355E-01 | 1.136457E-01 | -2.195411E-02 | 0 | 0 |
| 4 | 3.851886 | -8.608593E-02 | -4.419597E-02 | 6.410713E-02 | 1.24401E-01 | -2.299623E-01 | 1.329466E-01 | -2.547585E-02 | 0 | 0 |
| 5 | -1.437085 | 2.214169E-02 | -1.79029E-01 | 3.919986E-01 | -4.789131E-01 | 3.567576E-01 | -1.585439E-01 | 3.302828E-02 | 0 | 0 |
| 6 | 0 | 1.586151E-02 | -1.572388E-01 | 1.390015E-01 | -1.697977E-01 | 8.703827E-02 | -1.44816E-02 | 0 | 0 | 0 |
| 7 | 0 | 7.924553E-02 | -3.915451E-01 | 8.55248E-01 | -1.229126E+00 | 9.43911E-01 | -3.627525E-01 | 5.497884E-02 | 0 | 0 |
| 8 | 0 | 7.925303E-03 | -2.569864E-01 | 6.885524E-01 | -8.850485E-01 | 5.834002E-01 | -1.794248E-01 | 1.82739E-02 | 0 | 0 |
| 9 | 0 | -1.355391E-01 | 1.22362E-01 | -2.798371E-01 | 3.731677E-01 | -2.683335E-01 | 1.063333E-01 | -1.757133E-02 | 0 | 0 |
| 10 | 0 | -2.100938E-01 | 2.854368E-01 | -2.643152E-01 | 1.280272E-01 | -4.724373E-02 | 3.245155E-02 | -2.39018E-02 | 8.776053E-03 | -1.16801E-03 |
| 11 | 0 | -2.65772E-01 | 1.756926E-01 | 1.265331E-01 | -3.69254E-01 | 3.434502E-01 | -1.775731E-01 | 5.386509E-02 | -8.92601E-03 | 6.21737E-04 |
| 12 | -5.639571 | 4.137586E-02 | -1.833764E-01 | 2.79801E-01 | -2.630233E-01 | 1.36764E-01 | -4.116828E-02 | 7.410175E-03 | -7.710423E-04 | 3.70216E-05 |
| 13 | -12.45811 | 2.205649E-01 | -1.875235E-01 | 1.427752E-01 | -1.12637E-01 | 5.869072E-02 | -1.798207E-02 | 3.164386E-03 | -2.981312E-04 | 1.173233E-05 |
| 14 | 0 | -2.62073E-01 | 1.935345E-01 | -1.140371E-01 | 5.926052E-02 | -2.163445E-02 | 4.964629E-03 | -6.820896E-04 | 5.128578E-05 | -1.625805E-06 |
| 15 | -6.276503 | -1.475559E-01 | 1.059189E-01 | -5.872802E-02 | 2.256831E-02 | -5.775061E-03 | 9.610809E-04 | -1.000364E-04 | 5.93429E-06 | -1.54266E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.4 deg | 3.15 | mm | 0.063 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
