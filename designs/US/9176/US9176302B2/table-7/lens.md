# Miniature camera lens, 5 elements, 3.632 mm, f/1.9

- lens: US9176302B2/table-7
- source: US9176302B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.632
- f_number: 1.9
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte, Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.632 mm at f/1.9, with a half field of 37.65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 behind surface 1, as printed in the patent.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 37.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.71004 | 0.6 | 1.5441 / 56.12 | element 1, asphere |
| 2 | -14.23757 | 0.05 | air | asphere |
| 3 | 12.56709 | 0.36 | 1.6355 / 23.97 | element 2, asphere |
| 4 | 2.16674 | 0.3 | air | asphere |
| 5 | 15.79575 | 0.64 | 1.5441 / 56.12 | element 3, asphere |
| 6 | -5.26527 | 0.445 | air | asphere |
| 7 | -1.99996 | 0.35 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -0.79080 | 0.05 | air | asphere |
| 9 | 5.54594 | 0.445 | 1.5441 / 56.12 | element 5, asphere |
| 10 | 0.77532 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.5441 / 56.12 | filter or cover glass |
| 12 | infinity | 0.505 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.56895 | 7.8844E-03 | 7.7456E-03 | -3.6708E-02 | 2.8799E-02 | 7.5249E-04 | -1.4485E-01 | 1.3378E-01 |
| 2 | -165.43 | -2.3694E-02 | -5.9362E-02 | 4.0741E-02 | -5.7775E-02 | 5.3863E-02 | 5.3407E-02 | -3.1798E-02 |
| 3 | -538.56 | -3.065E-02 | -7.0756E-02 | 1.201E-01 | -6.7939E-02 | 7.224E-02 | 1.1917E-02 | -2.6352E-02 |
| 4 | -0.40909 | -1.8926E-02 | 2.293E-02 | 5.7662E-02 | -8.2444E-02 | 7.5386E-02 | -1.1097E-03 | -1.8408E-02 |
| 5 | -14.684 | -7.0097E-03 | -4.5025E-03 | 1.8693E-02 | 0 | 0 | 0 | 0 |
| 6 | 17.11 | -3.2237E-02 | -3.6052E-04 | 4.0023E-03 | 0 | 0 | 0 | 0 |
| 7 | 1.7011 | 1.1772E-02 | -5.0052E-02 | 5.4622E-02 | -1.9319E-02 | 4.4733E-06 | 5.3842E-04 | 1.9409E-03 |
| 8 | -4.4497 | -1.1327E-01 | 4.6664E-02 | -1.5077E-02 | 1.1005E-02 | -1.1498E-03 | -1.4936E-04 | -3.0432E-04 |
| 9 | 5.9229 | -1.2486E-01 | 2.3992E-02 | 2.8582E-04 | -4.9762E-04 | 6.1286E-06 | 1.3083E-05 | -2.5123E-06 |
| 10 | -6.5967 | -6.593E-02 | 2.0365E-02 | -5.3657E-03 | 7.852E-04 | -4.1459E-05 | -3.6754E-06 | 4.5662E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.632 | mm | 0.0145 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.65 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
