# Miniature camera lens, 4 elements, 3.63 mm, f/2.31

- lens: US11333848B2/example-5
- source: US11333848B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.31
- half_field_deg: 38.535
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.63 mm at f/2.31, with a
half field of 38.535 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.31 (focal length divided by entrance pupil diameter).
- Half field: 38.535 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.231 | air | stop |
| 2 | 1.369 | 0.742 | 1.54 / 56 | element 1, asphere |
| 3 | 52.594 | 0.073 | air | asphere |
| 4 | -6.130 | 0.25 | 1.66 / 20.37 | element 2, asphere |
| 5 | 26.675 | 0.463 | air | asphere |
| 6 | -2.539 | 1.009 | 1.54 / 56 | element 3, asphere |
| 7 | -1.056 | 0.376 | air | asphere |
| 8 | -2.886 | 0.363 | 1.54 / 56 | element 4, asphere |
| 9 | 1.890 | 0.174 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1693 | 4.4115E-02 | 4.1657E-02 | -1.217E-01 | 1.7749E-01 | -1.5405E-01 | -6.2958E-03 |
| 3 | 43.398 | 1.7719E-02 | -1.7849E-01 | -5.9335E-01 | 1.3164E+00 | -7.7884E-01 | -2.8923E-02 |
| 4 | 46.706 | 2.127E-01 | -2.8652E-01 | -2.8856E-01 | 9.9807E-01 | -5.4015E-01 | 5.8024E-02 |
| 5 | 30.835 | 2.3418E-01 | -1.13E-01 | -8.7197E-02 | 7.5765E-01 | -1.1758E+00 | 8.5685E-01 |
| 6 | -14.87 | -1.3542E-01 | -1.8851E-01 | 1.0021E+00 | -2.5217E+00 | 2.9616E+00 | -1.4795E+00 |
| 7 | -4.09 | -1.5909E-01 | 1.3815E-01 | -1.0093E-01 | 5.3274E-02 | 5.3274E-02 | 9.4498E-04 |
| 8 | -25.31 | -1.3073E-01 | 5.446E-02 | -4.6702E-03 | -1.3652E-03 | 3.2079E-04 | -1.9705E-05 |
| 9 | -12.523 | -7.2358E-02 | 2.1624E-02 | -4.3734E-03 | 3.4039E-04 | 1.6803E-05 | -2.8508E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0651 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56 the
  focal length is 3.634 mm and the rays meet; with the printed ones it is 3.687 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
