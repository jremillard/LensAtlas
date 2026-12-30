# Wide-angle lens, 3 elements, 0.58 mm, f/4

- lens: US8437091B2/example-8
- source: US8437091B2
- example: Example 8, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.58
- f_number: 4
- half_field_deg: 61.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide viewing angle optical lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.58 mm at f/4, with a
half field of 61.4 degrees.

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
- Half field: 61.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.329250 | 0.273 | 1.530 / 55.8 | element 1, asphere |
| 2 | 0.142860 | 0.667 | air | asphere |
| 3 | 0.973330 | 0.322 | 1.530 / 55.8 | element 2, asphere |
| 4 | -0.792900 | 0.053 | air | asphere |
| 5 | infinity | 0.226 | air | stop |
| 6 | 2.000290 | 0.389 | 1.530 / 55.8 | element 3, asphere |
| 7 | -0.786220 | 0.2 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.04484 | -1.84854E+00 | 6.86325E-01 | 5.85845E-01 | -3.52518E-01 |
| 2 | -1.54285 | 1.30316E+01 | -7.96331E+01 | 1.91055E+02 | -1.55943E+02 |
| 3 | -10 | 4.16902E-02 | -3.88644E+01 | 3.6056E+02 | -2.27978E+03 |
| 4 | -1 | -1.81157E+00 | -4.64127E+00 | -9.09302E+00 | 1.82602E+02 |
| 6 | -1 | 1.85088E+00 | -8.32064E+01 | 6.36782E+02 | -2.02288E+03 |
| 7 | 1.21 | 4.32511E+00 | -1.83293E+01 | -3.5079E+00 | 9.00853E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.58 | mm | 0.00894 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
