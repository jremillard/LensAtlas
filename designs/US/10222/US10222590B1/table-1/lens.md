# Miniature camera lens, 7 elements, 4.052 mm, f/2.05

- lens: US10222590B1/table-1
- source: US10222590B1
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.052
- f_number: 2.05
- half_field_deg: 36.455
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 13 aspheric surfaces. The focal length is 4.052 mm at f/2.05, with a half field of
36.455 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.076 behind surface 1, as printed in the patent.
- F-number 2.05 (focal length divided by entrance pupil diameter).
- Half field: 36.455 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.214 | 0.215 | 1.7847 / 25.72 | element 1, asphere |
| 2 | 1.722 | 0.096 | air |  |
| 3 | 2.300 | 0.5 | 1.5441 / 56.12 | element 2, asphere |
| 4 | -47.414 | 0.097 | air | asphere |
| 5 | 20.668 | 0.5 | 1.5441 / 56.12 | element 3, asphere |
| 6 | -82.457 | 0.097 | air | asphere |
| 7 | 33.147 | 0.456 | 1.6713 / 19.24 | element 4, asphere |
| 8 | -157.496 | 0.444 | air | asphere |
| 9 | 98.347 | 0.25 | 1.6713 / 19.24 | element 5, asphere |
| 10 | 7.419 | 0.308 | air | asphere |
| 11 | -5.074 | 0.95 | 1.5441 / 56.12 | element 6, asphere |
| 12 | -0.940 | 0.02 | air | asphere |
| 13 | 6.445 | 0.733 | 1.5441 / 56.12 | element 7, asphere |
| 14 | 0.880 | 0.882 | air | asphere |
| 15 | infinity | 0.167 | 1.5168 / 64.17 | filter or cover glass |
| 16 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.6181 | -1.9511E-02 | -2.212E-02 | -7.2034E-04 | -1.1529E-03 | -4.0356E-03 | -1.6161E-03 | 1.9678E-03 |
| 3 | 0.31509 | -3.2503E-02 | 9.2213E-03 | -4.0771E-03 | 2.3721E-02 | -2.1508E-03 | 0 | 0 |
| 4 | 0 | 9.1679E-04 | 1.7307E-02 | -7.3138E-03 | 1.4565E-02 | -2.9828E-03 | 0 | 0 |
| 5 | -80.945 | 7.2908E-02 | 1.2514E-02 | -2.4013E-04 | 6.3297E-03 | -1.079E-03 | -3.3576E-03 | 9.7619E-04 |
| 6 | 0 | -3.2922E-02 | 1.2423E-03 | 5.4168E-03 | 8.9444E-03 | -1.771E-03 | 0 | 0 |
| 7 | -66.873 | -6.4406E-02 | 7.0061E-03 | 1.0226E-02 | 4.9371E-03 | -3.255E-03 | -1.606E-03 | 1.0331E-03 |
| 8 | 0 | -3.3742E-02 | -2.006E-02 | 2.1627E-02 | -9.1801E-03 | -6.3623E-03 | 2.911E-03 | 1.9904E-04 |
| 9 | 0 | -8.5542E-02 | -2.288E-02 | -2.7818E-02 | 1.3757E-02 | 1.5279E-03 | -2.8806E-03 | -1.0342E-03 |
| 10 | 15.59 | -6.6648E-02 | -9.0663E-03 | 2.5041E-03 | 4.8732E-04 | 9.0162E-04 | 0 | 0 |
| 11 | 6.868 | -3.8233E-02 | 3.2597E-02 | -9.5062E-03 | -5.7577E-04 | 9.0123E-04 | 0 | 0 |
| 12 | -3.5695 | -7.1713E-02 | 1.6504E-02 | -1.8294E-03 | 2.2799E-04 | -1.3706E-05 | 0 | 0 |
| 13 | -0.97539 | -2.235E-02 | 6.2844E-04 | 1.9561E-04 | 5.4982E-05 | -8.7801E-06 | 0 | 0 |
| 14 | -4.8744 | -1.3835E-02 | 1.6664E-03 | -1.6027E-04 | 1.1847E-05 | -5.2006E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.052 | mm | 0.04 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
