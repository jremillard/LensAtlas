# Wide-angle lens, 3 elements, 0.44 mm, f/4

- lens: US8437091B2/example-1
- source: US8437091B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.44
- f_number: 4
- half_field_deg: 69.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide viewing angle optical lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.44 mm at f/4, with a
half field of 69.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 4 (focal length divided by entrance pupil diameter).
- Half field: 69.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.430300 | 0.324 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.244580 | 0.384 | air | asphere |
| 3 | 0.447710 | 0.475 | 1.634 / 23.8 | element 2, asphere |
| 4 | 1.421600 | 0.011 | air | asphere |
| 5 | infinity | 0.092 | air | stop |
| 6 | -4.171000 | 0.49 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.333250 | 0.12 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.12 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 | filter or cover glass |
| 11 | infinity | 0.124 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.88843 | -6.25084E-03 | -2.29665E-01 | 2.29131E-01 | -7.18359E-02 |
| 2 | -1.957219 | 3.27896E+00 | -3.3718E+01 | 7.0754E+02 | -2.93064E+03 |
| 3 | -2.55089 | 2.97762E+00 | 1.10426E+01 | 1.21348E+02 | -1.15225E+03 |
| 4 | -2 | 7.14909E+00 | -1.35237E+03 | 1.69735E+05 | -7.04211E+06 |
| 6 | 56.9795 | -3.55947E+00 | -1.02957E+01 | 8.47371E+02 | -5.50679E+03 |
| 7 | -1 | -6.49789E-01 | 0 | -6.28308E+01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.44 | mm | 0.00603 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
