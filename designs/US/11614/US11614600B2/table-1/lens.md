# Miniature camera lens, 7 elements, 1.122 mm, f/2.06

- lens: US11614600B2/table-1
- source: US11614600B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.122
- f_number: 2.06
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly
including seven lenses of -+++-+ refractive powers, and electronic device comprising same". It has 7
elements and 12 aspheric surfaces. The focal length is 1.122 mm at f/2.06, with a half field of 90
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.06 (focal length divided by entrance pupil diameter).
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.25189 | 0.8 | 1.516798 / 64.1983 | element 1 |
| 2 | 2.32022 | 0.5 | air |  |
| 3 | 3.32394 | 0.4 | 1.544100 / 56.0900 | element 2, asphere |
| 4 | 0.73295 | 0.243876 | air | asphere |
| 5 | 1.46374 | 0.516576 | 1.651000 / 21.4900 | element 3, asphere |
| 6 | 2.53788 | 0.264787 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.61692 | 0.562691 | 1.544100 / 56.0900 | element 4, asphere |
| 9 | -1.08645 | 0.1 | air | asphere |
| 10 | 5.19788 | 0.792388 | 1.544100 / 56.0900 | element 5, asphere |
| 11 | -1.01321 | 0.05 | air | asphere |
| 12 | -0.57192 | 0.4 | 1.651000 / 21.4900 | element 6, asphere |
| 13 | -1.41920 | 0.073161 | air | asphere |
| 14 | 0.83681 | 0.388516 | 1.544100 / 56.0900 | element 7, asphere |
| 15 | 1.11869 | 0.248005 | air | asphere |
| 16 | infinity | 0.11 | 1.516798 / 64.1983 | filter or cover glass |
| 17 | infinity | 0.656748 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 3.169042 | 1.20349E-02 | -4.47045E-03 | -2.75433E-03 | 5.93702E-04 | -2.65948E-06 | -2.82817E-06 | 3.69432E-07 |
| 4 | -0.697011 | -9.34643E-02 | 4.45539E-03 | -1.18349E-01 | -3.88768E-01 | 3.11568E-01 | 8.673E-02 | 0 |
| 5 | -14.536673 | 4.64017E-01 | -1.0058E+00 | 1.33799E+00 | -1.05032E+00 | 5.0037E-02 | 1.91012E-01 | 6.70344E-02 |
| 6 | 15.351812 | 1.84336E-01 | -1.67471E-01 | 1.55373E+00 | -2.67437E+00 | -2.77134E-11 | -2.54484E-12 | -2.57489E-13 |
| 8 | -11.720066 | 1.24242E-01 | -3.38828E-01 | 1.26348E+00 | -1.13609E+00 | 2.20196E-10 | 6.14282E-12 | 8.35866E-13 |
| 9 | 0.368388 | 9.39502E-02 | 7.31963E-02 | -3.74933E-01 | 1.00279E+00 | -1.63502E-07 | -2.59908E-08 | -4.81175E-09 |
| 10 | 9.609593 | -2.49548E-02 | -1.02427E-01 | 9.28604E-02 | 8.53601E-03 | -9.80229E-02 | 2.35361E-02 | -1.55101E-02 |
| 11 | -0.392075 | 9.02672E-02 | 1.23536E-02 | 1.94594E-03 | -2.8815E-02 | 2.40951E-02 | 5.50832E-03 | -4.34572E-03 |
| 12 | -3.308583 | 2.12772E-01 | -3.89706E-01 | 2.82509E-01 | -1.72787E-01 | -4.25827E-02 | 5.75821E-02 | -3.68409E-03 |
| 13 | -4.951383 | 3.79219E-01 | -2.62061E-01 | 6.80933E-02 | -9.27615E-04 | -2.37555E-03 | -1.01668E-03 | 6.39924E-04 |
| 14 | -3.584649 | -1.04569E-01 | -1.00895E-01 | -2.12065E-03 | 1.36775E-02 | 2.23811E-03 | 4.56626E-04 | -3.63053E-04 |
| 15 | -0.987273 | -2.17406E-01 | -9.44872E-03 | 2.79297E-02 | -6.70624E-03 | -1.06503E-03 | -1.3413E-04 | 1.53325E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.122 | mm | 0.00449 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
