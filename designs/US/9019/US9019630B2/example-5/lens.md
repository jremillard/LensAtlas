# Miniature camera lens, 3 elements, 2.82 mm, f/2.58

- lens: US9019630B2/example-5
- source: US9019630B2
- example: Example 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.58
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Lens assembly of optical
imaging system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.82 mm at f/2.58,
with a half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.58 (focal length divided by entrance pupil diameter).
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.653 | 0.528 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.117 | -0.068 | air | asphere |
| 3 | infinity | 0.489 | air | stop |
| 4 | -0.687 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.941 | 0.616 | air | asphere |
| 6 | 1.914 | 0.584 | 1.650 / 21.4 | element 3, asphere |
| 7 | 1.472 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.6368 | 3.7375E-02 | -1.9509E-01 | -1.5605E+00 | 3.6067E+00 | -4.7412E+00 | 0 |
| 2 | 0.19636 | -3.1481E-01 | -4.4794E-01 | 2.2946E+00 | -6.8502E+00 | 7.7828E+00 | 0 |
| 4 | -1.4805 | -1.4855E-01 | 9.9527E-01 | 8.7122E+00 | -2.9305E+01 | 2.6425E+01 | 0 |
| 5 | -2.5717 | -1.5227E-01 | 1.1881E+00 | 2.1143E+00 | -4.9754E+00 | 2.0035E+00 | 0 |
| 6 | -0.60079 | -3.3094E-01 | 1.5975E-01 | -4.6899E-02 | 6.0024E-03 | -1.7764E-02 | 9.2404E-03 |
| 7 | -5.7951 | -1.5807E-01 | 6.1468E-02 | -3.0917E-02 | 1.3806E-02 | -5.6149E-03 | 1.0127E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
