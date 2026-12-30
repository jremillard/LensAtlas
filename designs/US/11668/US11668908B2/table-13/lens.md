# Miniature camera lens, 6 elements, 5.41 mm, f/1.90

- lens: US11668908B2/table-13
- source: US11668908B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.41
- f_number: 1.90
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.41 mm at f/1.90, with a half field
of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5748 behind surface 1, as printed in the patent.
- F-number 1.90 (focal length divided by entrance pupil diameter).
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0384 | 0.853 | 1.55 / 56.1 | element 1, asphere |
| 2 | 11.6331 | 0.1069 | air | asphere |
| 3 | 10.1378 | 0.4094 | 1.68 / 19.2 | element 2, asphere |
| 4 | 4.1706 | 0.45 | air | asphere |
| 5 | -20.9947 | 0.4082 | 1.55 / 56.1 | element 3, asphere |
| 6 | -31.0941 | 0.1371 | air | asphere |
| 7 | -261.6460 | 0.3613 | 1.67 / 20.4 | element 4, asphere |
| 8 | -786.3510 | 0.5683 | air | asphere |
| 9 | 16.6836 | 0.6385 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.9520 | 1.0169 | air | asphere |
| 11 | -5.0954 | 0.4867 | 1.54 / 55.9 | element 6, asphere |
| 12 | 3.2264 | 0.4758 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1434 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4622 | 3.6684E-02 | 2.87E-03 | -1.08E-02 | 1.9352E-02 | -2.021E-02 | 1.3395E-02 | -5.54E-03 | 1.307E-03 | -1.4E-04 |
| 2 | -2.4242 | -2.43E-02 | 1.7295E-02 | 2.467E-03 | -2.664E-02 | 4.1513E-02 | -3.59E-02 | 1.8126E-02 | -4.96E-03 | 5.64E-04 |
| 3 | -13.1735 | -3.326E-02 | 3.2541E-02 | -1.026E-02 | -5.58E-03 | 1.659E-02 | -1.764E-02 | 1.0677E-02 | -3.44E-03 | 4.58E-04 |
| 4 | -6.6647 | -4.3E-04 | 1.5518E-02 | 2.8795E-02 | -1.0931E-01 | 2.2092E-01 | -2.708E-01 | 2.024E-01 | -8.425E-02 | 1.5157E-02 |
| 5 | -4.6045 | -4.662E-02 | -3.172E-02 | 1.2984E-01 | -4.1361E-01 | 7.7765E-01 | -9.0144E-01 | 6.3019E-01 | -2.4391E-01 | 4.035E-02 |
| 6 | -71.6299 | -9.225E-02 | 3.8619E-02 | -4.702E-02 | 5.7997E-02 | -6.27E-02 | 4.087E-02 | -1.483E-02 | 2.808E-03 | -1.9E-04 |
| 7 | 50 | -1.2796E-01 | 6.3824E-02 | -4.946E-02 | 6.6265E-02 | -7.447E-02 | 4.7203E-02 | -1.726E-02 | 3.755E-03 | -4E-04 |
| 8 | 50 | -9.542E-02 | 3.3585E-02 | -1.084E-02 | 1.1355E-02 | -1.319E-02 | 7.992E-03 | -2.72E-03 | 5.32E-04 | -4.7E-05 |
| 9 | -71.5979 | -2.599E-02 | -1.79E-02 | 1.3793E-02 | -1.03E-02 | 6.347E-03 | -2.57E-03 | 6.13E-04 | -7.6E-05 | 3.81E-06 |
| 10 | -4.3849 | -5.5E-05 | -1.566E-02 | 6.524E-03 | -2.13E-03 | 7.93E-04 | -2E-04 | 2.64E-05 | -1.7E-06 | 4.11E-08 |
| 11 | 0.1592 | -7.582E-02 | 2.4301E-02 | -2.97E-03 | 9.76E-05 | 1.76E-05 | -2.5E-06 | 1.48E-07 | -4.2E-09 | 4.83E-11 |
| 12 | -14.936 | -4.04E-02 | 1.0721E-02 | -1.92E-03 | 2.44E-04 | -2.4E-05 | 1.79E-06 | -9.2E-08 | 2.88E-09 | -4.1E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.0877 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.667 for 1.67 / 20.4, 1.678 for 1.68 / 19.2 the focal length is 5.408 mm
  and the rays meet; with the printed ones it is 5.331 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
- The patent does not print the F-number and the field directly. They follow from two conditions of
  its Table 19: TTL f / (ImgH EPD) = 2.56 and f tan(half field) = 4.53 mm. The image height is 4.65
  mm.
