# Miniature camera lens, 4 elements, 3.66 mm, f/2.28

- lens: US11333848B2/example-6
- source: US11333848B2
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.28
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.66 mm at f/2.28, with a
half field of 38.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.28 (focal length divided by entrance pupil diameter).
- Half field: 38.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.232 | air | stop |
| 2 | 1.395 | 0.714 | 1.54 / 56 | element 1, asphere |
| 3 | 11.958 | 0.08 | air | asphere |
| 4 | -9.218 | 0.271 | 1.66 / 20.37 | element 2, asphere |
| 5 | 18.270 | 0.48 | air | asphere |
| 6 | -2.111 | 0.786 | 1.54 / 56 | element 3, asphere |
| 7 | -1.279 | 0.616 | air | asphere |
| 8 | 3.690 | 0.32 | 1.54 / 56 | element 4, asphere |
| 9 | 1.126 | 0.396 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.12082 | -6.3568E-03 | 1.9451E-02 | -2.9149E-02 | -9.5615E-02 | 1.4288E-01 | -4.5464E-02 | -7.6204E-02 |
| 3 | 78.465 | -5.0949E-02 | -1.6001E-03 | -9.3645E-01 | 1.9573E+00 | -1.8095E+00 | 6.3756E-01 | 4.9656E-02 |
| 4 | 25.602 | 8.1926E-02 | -1.3533E-02 | -7.2169E-01 | 1.4126E+00 | -8.8551E-01 | -2.1335E-01 | 4.7073E-01 |
| 5 | -70.75 | 1.6711E-01 | 9.3835E-02 | -5.4193E-01 | 1.5461E+00 | -1.99E+00 | 1.0878E+00 | 2.2125E-02 |
| 6 | 4.3352 | -4.2282E-03 | -8.3668E-02 | 1.4161E-01 | -3.219E-02 | -9.7599E-02 | 1.2699E-01 | -1.7275E-02 |
| 7 | -0.47909 | -3.7054E-03 | -6.8611E-03 | 1.7063E-02 | -2.6626E-02 | 2.4413E-02 | -7.0053E-03 | 4.8607E-04 |
| 8 | -171.69 | -3.303E-01 | 2.0147E-01 | -6.6771E-02 | 1.3536E-02 | -1.5456E-03 | 8.084E-05 | -8.3555E-07 |
| 9 | -8.4659 | -1.464E-01 | 7.2826E-02 | -2.4643E-02 | 5.215E-03 | -6.3951E-04 | 3.4039E-05 | 8.3461E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0648 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56 the
  focal length is 3.666 mm and the rays meet; with the printed ones it is 3.717 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
