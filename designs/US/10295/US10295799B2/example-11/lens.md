# Miniature camera lens, 4 elements, 6.69 mm, f/1.8

- lens: US10295799B2/example-11
- source: US10295799B2
- example: Example 11, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.69
- f_number: 1.8
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent
"Imaging lens and imaging apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is
6.69 mm at f/1.8, with a half field of 25 degrees.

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
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4468 | 2.6 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.45 | air |  |
| 3 | -5.1516 | 0.8 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 4.5142 | 0.3 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.1892 | 1.5209 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -3.9776 | 0.1 | air | asphere |
| 8 | 2.8318 | 3 | 1.53114 / 55.44 | element 4, asphere |
| 9 | -109.2822 | 1.2 | air | asphere |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.4257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | 0 |
| 4 | -1 | 2.1253833E-02 | -6.9377651E-02 | 1.1754122E-01 | -1.1295246E-01 | 5.7845558E-02 | -1.2531969E-02 | 0 |
| 6 | -1 | 2.0035781E-03 | 1.8355296E-02 | -1.2555852E-01 | 1.3604802E-01 | -6.6633174E-02 | 7.9496932E-03 | 4.0732216E-04 |
| 7 | -1 | -9.2969481E-02 | 4.0710493E-02 | -2.4521762E-02 | 2.2087781E-02 | -1.4280318E-02 | 3.1527749E-03 | 5.4616528E-05 |
| 8 | 0.1600226 | -8.7771835E-02 | 2.0074535E-02 | 2.2984189E-02 | -1.7270576E-02 | 2.5165439E-03 | 3.4951598E-04 | 7.2759816E-05 |
| 9 | 0 | 2.192489E-03 | -3.2887883E-03 | -6.8661731E-04 | 1.2219516E-03 | -1.2147368E-04 | -2.5247503E-05 | -1.0060383E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 6.7002056E-04 | 3.5740774E-04 | 4.5984776E-05 | -4.8086223E-05 | -4.2917095E-05 | -4.9114816E-05 | -1.0845443E-05 |
| 7 | 2.517711E-05 | -6.8785363E-06 | -1.1788663E-05 | -2.9265695E-06 | -1.9875389E-06 | -3.3425092E-08 | -9.7531463E-08 |
| 8 | -1.9873366E-06 | -2.4952922E-05 | 0 | 0 | 0 | 0 | 0 |
| 9 | -3.5199431E-06 | 2.5158087E-07 | 1.4966181E-06 | 1.0935638E-06 | 4.8170655E-07 | 1.6301883E-08 | -1.4923426E-07 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | -2.5002837E-06 | 4.5661386E-06 | 4.0263803E-06 | -8.43704E-07 |
| 7 | 3.4127173E-07 | 5.9301006E-08 | -4.9378497E-09 | -1.5236796E-08 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.69 | mm | 0.0268 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
