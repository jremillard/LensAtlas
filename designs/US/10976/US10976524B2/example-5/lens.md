# Wide-angle lens, 5 elements, 2.07 mm, f/2.2

- lens: US10976524B2/example-5
- source: US10976524B2
- example: Example 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 2.2
- half_field_deg: 61.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is 2.07 mm
at f/2.2, with a half field of 61.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 61.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 8.363 | 0.344 | 1.54 / 55.9 | element 1, asphere |
| 3 | 2.002 | 0.552 | air | asphere |
| 4 | infinity | 0.007 | air | stop |
| 5 | 8.598 | 0.811 | 1.54 / 55.9 | element 2, asphere |
| 6 | -1.153 | 0.053 | air | asphere |
| 7 | 4.475 | 0.311 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.778 | 0.283 | air | asphere |
| 9 | -11.472 | 0.953 | 1.54 / 55.9 | element 4, asphere |
| 10 | -0.978 | 0.26 | air | asphere |
| 11 | 2.169 | 0.46 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.824 | 0.46 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 40.456 | 2.58E-01 | -1.4963E-01 | 8.3934E-02 | -3.273E-03 | -8.439E-03 | -5.9767E-03 |
| 3 | 0.27838 | 4.643E-01 | 1.3673E-01 | -6.2221E-01 | 9.9842E-01 | 2.9802E+00 | -5.4406E+00 |
| 5 | -43.709 | -5.4882E-02 | -4.302E-01 | 1.0017E+00 | 2.8355E+00 | -3.976E+01 | 7.405E+01 |
| 6 | -1.6326 | -1.7254E-01 | 2.8502E-02 | -3.0929E-01 | -2.0548E-01 | 9.6324E-01 | -1.2711E+00 |
| 7 | 17.734 | -2.8153E-01 | 3.3858E-01 | -5.2822E-01 | 4.2556E-01 | -2.2861E-01 | 3.008E-02 |
| 8 | -9.5885 | -7.9775E-02 | 1.3949E-01 | -1.4965E-01 | 7.1005E-02 | -9.2714E-03 | -4.0156E-03 |
| 9 | 71.18 | 5.7809E-02 | -2.1854E-02 | 6.0269E-02 | -5.4681E-02 | 2.3103E-02 | -3.7836E-03 |
| 10 | -2.4791 | -2.6402E-02 | 1.0691E-02 | 1.3077E-02 | -1.0371E-02 | 1.0164E-02 | -2.7739E-03 |
| 11 | -32.02 | -9.0988E-02 | -7.0804E-03 | -2.9019E-04 | 7.6312E-03 | -5.4486E-03 | 1.071E-03 |
| 12 | -5.0302 | -9.0837E-02 | 2.8463E-02 | -6.3725E-03 | 7.633E-04 | -5.6534E-05 | 1.843E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.0388 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.661 for 1.66 / 20.4 the focal length is 2.068 mm and the rays meet; with the printed ones it is
  2.102 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
