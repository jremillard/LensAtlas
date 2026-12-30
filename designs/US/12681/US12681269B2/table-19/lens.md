# Miniature camera lens, 9 elements, 6.6506 mm, f/1.49

- lens: US12681269B2/table-19
- source: US12681269B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.6506
- f_number: 1.49
- half_field_deg: 40.8295
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.6506 mm at f/1.49, with a
half field of 40.8295 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.49 (focal length divided by entrance pupil diameter).
- Half field: 40.8295 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.037 | 1.181 | 1.544 / 55.99 | element 1, asphere |
| 2 | 12.782 | 0.123 | air | asphere |
| 3 | 3.958 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | 2.790 | 0.497 | air | asphere |
| 5 | 7.154 | 0.39 | 1.544 / 55.99 | element 3, asphere |
| 6 | 8.142 | 0.172 | air | asphere |
| 7 | 8.859 | 0.259 | 1.544 / 55.99 | element 4, asphere |
| 8 | 27.242 | 0.507 | air | asphere |
| 9 | 75.507 | 0.344 | 1.671 / 19.24 | element 5, asphere |
| 10 | 28.933 | 0.126 | air | asphere |
| 11 | 404.015 | 0.33 | 1.544 / 55.99 | element 6, asphere |
| 12 | 50.116 | 0.317 | air | asphere |
| 13 | 5.504 | 0.405 | 1.614 / 25.94 | element 7, asphere |
| 14 | 3.208 | 0.178 | air | asphere |
| 15 | 2.260 | 0.608 | 1.567 / 37.40 | element 8, asphere |
| 16 | 7.995 | 0.795 | air | asphere |
| 17 | 5.277 | 0.444 | 1.535 / 55.74 | element 9, asphere |
| 18 | 2.091 | 0.316 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.706 | 3.335E-03 | -4.145E-03 | 1.059E-02 | -1.473E-02 | 1.304E-02 | -7.704E-03 | 3.124E-03 | -8.829E-04 | 1.743E-04 | -2.379E-05 | 2.179E-06 | -1.265E-07 | 4.142E-09 | -5.683E-11 |
| 2 | -11.477 | -2.415E-02 | 3.943E-02 | -3.508E-02 | 1.958E-02 | -7.69E-03 | 3.029E-03 | -1.704E-03 | 9.363E-04 | -3.66E-04 | 9.556E-05 | -1.639E-05 | 1.776E-06 | -1.106E-07 | 3.015E-09 |
| 3 | -12.668 | -4.159E-02 | 7.232E-02 | -6.691E-02 | 3.234E-02 | -8.171E-04 | -1.093E-02 | 8.795E-03 | -3.942E-03 | 1.169E-03 | -2.384E-04 | 3.334E-05 | -3.065E-06 | 1.672E-07 | -4.105E-09 |
| 4 | -5.031 | -2.944E-02 | 4.81E-02 | 3.494E-03 | -1.518E-01 | 3.291E-01 | -4.042E-01 | 3.295E-01 | -1.87E-01 | 7.499E-02 | -2.115E-02 | 4.103E-03 | -5.209E-04 | 3.894E-05 | -1.3E-06 |
| 5 | -23.61 | -1.302E-02 | 3.681E-02 | -1.016E-01 | 1.92E-01 | -2.492E-01 | 2.261E-01 | -1.468E-01 | 6.908E-02 | -2.359E-02 | 5.801E-03 | -1.002E-03 | 1.156E-04 | -7.991E-06 | 2.503E-07 |
| 6 | -90.322 | 1.325E-03 | -4.768E-02 | 1.837E-01 | -4.809E-01 | 8.398E-01 | -1.018E+00 | 8.792E-01 | -5.485E-01 | 2.478E-01 | -8.031E-02 | 1.82E-02 | -2.736E-03 | 2.452E-04 | -9.911E-06 |
| 7 | -72.419 | -1.465E-03 | -7.736E-03 | 1.056E-02 | -1.182E-02 | 1.074E-05 | 1.579E-02 | -2.121E-02 | 1.516E-02 | -6.817E-03 | 2.013E-03 | -3.887E-04 | 4.671E-05 | -3.089E-06 | 8.083E-08 |
| 8 | 61.158 | -2.228E-03 | -4.251E-02 | 1.713E-01 | -4.355E-01 | 7.274E-01 | -8.366E-01 | 6.809E-01 | -3.979E-01 | 1.675E-01 | -5.031E-02 | 1.051E-02 | -1.45E-03 | 1.187E-04 | -4.366E-06 |
| 9 | -1 | -2.641E-02 | 7.575E-03 | 5.248E-03 | -4.218E-02 | 9.253E-02 | -1.222E-01 | 1.081E-01 | -6.631E-02 | 2.846E-02 | -8.515E-03 | 1.737E-03 | -2.303E-04 | 1.787E-05 | -6.15E-07 |
| 10 | -1 | -2.983E-03 | -6.158E-02 | 1.423E-01 | -2.079E-01 | 2.1E-01 | -1.544E-01 | 8.423E-02 | -3.407E-02 | 1.011E-02 | -2.155E-03 | 3.198E-04 | -3.124E-05 | 1.799E-06 | -4.619E-08 |
| 11 | 85.095 | 3.705E-02 | -7.501E-02 | 7.454E-02 | -3.581E-02 | -2.769E-03 | 1.425E-02 | -9.141E-03 | 3.253E-03 | -7.463E-04 | 1.149E-04 | -1.184E-05 | 7.849E-07 | -3.028E-08 | 5.171E-10 |
| 12 | -100 | 1.349E-02 | -7.017E-03 | -4.173E-02 | 7.602E-02 | -6.78E-02 | 3.772E-02 | -1.418E-02 | 3.736E-03 | -6.995E-04 | 9.295E-05 | -8.588E-06 | 5.256E-07 | -1.918E-08 | 3.163E-10 |
| 13 | -1 | -5.237E-02 | 7.23E-02 | -7.729E-02 | 5.538E-02 | -2.732E-02 | 9.633E-03 | -2.518E-03 | 4.983E-04 | -7.487E-05 | 8.396E-06 | -6.762E-07 | 3.664E-08 | -1.187E-09 | 1.729E-11 |
| 14 | -23.06 | -8.052E-02 | 8.871E-02 | -7.736E-02 | 4.672E-02 | -1.911E-02 | 5.379E-03 | -1.066E-03 | 1.506E-04 | -1.519E-05 | 1.083E-06 | -5.298E-08 | 1.686E-09 | -3.125E-11 | 2.54E-13 |
| 15 | -8.644 | -3.533E-03 | 7.01E-03 | -1.291E-02 | 7.527E-03 | -2.503E-03 | 4.925E-04 | -5.29E-05 | 1.512E-06 | 3.814E-07 | -6.03E-08 | 4.385E-09 | -1.82E-10 | 4.162E-12 | -4.09E-14 |
| 16 | -99.129 | 6.459E-02 | -4.142E-02 | 1.655E-02 | -5.002E-03 | 1.093E-03 | -1.715E-04 | 1.935E-05 | -1.57E-06 | 9.122E-08 | -3.747E-09 | 1.06E-10 | -1.962E-12 | 2.134E-14 | -1.034E-16 |
| 17 | -28.954 | -7.14E-02 | 7.196E-03 | 4.295E-03 | -1.881E-03 | 3.799E-04 | -4.791E-05 | 4.118E-06 | -2.5E-07 | 1.084E-08 | -3.341E-10 | 7.138E-12 | -1.005E-13 | 8.38E-16 | -3.133E-18 |
| 18 | -7.755 | -4.111E-02 | 3.709E-03 | 2.079E-03 | -9.454E-04 | 1.924E-04 | -2.365E-05 | 1.913E-06 | -1.056E-07 | 4.025E-09 | -1.053E-10 | 1.838E-12 | -2.017E-14 | 1.226E-16 | -2.989E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6506 | mm | 0.0266 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
