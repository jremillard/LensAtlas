# Wide-angle lens, 6 elements, 1.077 mm, f/2.09

- lens: US10877251B2/table-9
- source: US10877251B2
- example: Table 5-1, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.077
- f_number: 2.09
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.077 mm at f/2.09, with a half field of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.09 (focal length divided by entrance pupil diameter).
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.604 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.500 | 2.15 | air |  |
| 3 | 4015.355 | 0.582 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.191 | 0.923 | air | asphere |
| 5 | 5084.865 | 1.923 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.741 | 0.256 | air | asphere |
| 7 | infinity | 0.316 | air | stop |
| 8 | 1.894 | 1.235 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.398 | 0.1 | air | asphere |
| 10 | -1.388 | 0.48 | 1.64 / 23.5 | element 5, asphere |
| 11 | 2.450 | 0.1 | air | asphere |
| 12 | 2.788 | 1.455 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.594 | 0.893 | air | asphere |
| 14 | infinity | 1 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.1418E-03 | -2.5227E-04 | 4.5632E-06 |
| 4 | 0 | 1.1635E-02 | -1.3295E-02 | 7.1655E-03 |
| 5 | 0 | -1.5043E-02 | -6.7712E-03 | 1.0319E-03 |
| 6 | 0 | -4.9215E-02 | 1.6202E-02 | -5.007E-03 |
| 8 | 0 | -4.4369E-02 | 6.178E-02 | -6.1856E-02 |
| 9 | 0 | 8.5705E-02 | -8.1665E-03 | -7.8189E-02 |
| 10 | 0 | -2.19E-03 | -5.1467E-03 | -7.0914E-02 |
| 11 | 0 | -4.2037E-02 | -3.2857E-03 | 7.1188E-03 |
| 12 | 0 | -4.2164E-02 | -5.9264E-03 | -1.0007E-03 |
| 13 | 0 | 2.6213E-02 | 3.3206E-03 | 9.0764E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.077 | mm | 0.00431 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
