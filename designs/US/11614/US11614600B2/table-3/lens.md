# Miniature camera lens, 7 elements, 1.08 mm, f/2.07

- lens: US11614600B2/table-3
- source: US11614600B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.08
- f_number: 2.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly
including seven lenses of -+++-+ refractive powers, and electronic device comprising same". It has 7
elements and 12 aspheric surfaces. The focal length is 1.08 mm at f/2.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.07 (focal length divided by entrance pupil diameter).
- Field: image heights up to 1.583.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.516798 / 64.1983 | element 1 |
| 2 | 2.49348 | 0.5 | air |  |
| 3 | 3.22500 | 0.400485 | 1.544100 / 56.0900 | element 2, asphere |
| 4 | 0.75775 | 0.279672 | air | asphere |
| 5 | 1.60354 | 0.585104 | 1.651000 / 21.4900 | element 3, asphere |
| 6 | 2.67925 | 0.27238 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.75067 | 0.58958 | 1.544100 / 56.0900 | element 4, asphere |
| 9 | -1.08783 | 0.100739 | air | asphere |
| 10 | 5.88269 | 0.987371 | 1.544100 / 56.0900 | element 5, asphere |
| 11 | -0.98767 | 0.050034 | air | asphere |
| 12 | -0.56283 | 0.4 | 1.651000 / 21.4900 | element 6, asphere |
| 13 | -1.39395 | 0.073515 | air | asphere |
| 14 | 0.86394 | 0.388311 | 1.544100 / 56.0900 | element 7, asphere |
| 15 | 1.18641 | 0.232998 | air | asphere |
| 16 | infinity | 0.11 | 1.516798 / 64.1983 | filter or cover glass |
| 17 | infinity | 0.653432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 2.086989 | 9.52955E-03 | -7.08916E-03 | -3.09705E-03 | 1.10595E-03 | -2.65948E-06 | -2.82817E-06 | 3.69432E-07 |
| 4 | -0.657946 | -9.43829E-02 | 1.50038E-02 | -9.755E-02 | -3.84638E-01 | 3.11568E-01 | 8.673E-02 | 0 |
| 5 | -18.38818 | 4.71959E-01 | -1.00573E+00 | 1.33701E+00 | -1.03838E+00 | 5.0037E-02 | 1.91012E-01 | 6.70344E-02 |
| 6 | 15.998948 | 1.73906E-01 | -1.9502E-01 | 1.32372E+00 | -2.28886E+00 | -2.77134E-11 | -2.54484E-12 | -2.57489E-13 |
| 8 | -10.557539 | 1.24105E-01 | -3.08129E-01 | 1.20779E+00 | -1.12014E+00 | 2.20196E-10 | 6.14282E-12 | 8.35866E-13 |
| 9 | 0.300612 | 9.79892E-02 | 8.82801E-02 | -3.62851E-01 | 9.9592E-01 | -1.63502E-07 | -2.59908E-08 | -4.81175E-09 |
| 10 | 12.690451 | -2.71409E-02 | -1.04552E-01 | 8.98725E-02 | 1.41061E-02 | -9.80229E-02 | 2.35361E-02 | -1.55101E-02 |
| 11 | -0.396263 | 9.45953E-02 | 1.1563E-02 | 6.00382E-05 | -3.10551E-02 | 2.40951E-02 | 5.50832E-03 | -4.34572E-03 |
| 12 | -3.182824 | 2.15358E-01 | -3.83576E-01 | 2.88585E-01 | -1.67401E-01 | -4.25827E-02 | 5.75821E-02 | -3.68409E-03 |
| 13 | -4.610706 | 3.76356E-01 | -2.5647E-01 | 6.15895E-02 | 7.75436E-03 | -2.37555E-03 | -1.01668E-03 | 6.39924E-04 |
| 14 | -3.993978 | -1.15322E-01 | -1.05481E-01 | -2.47021E-03 | 2.11153E-02 | 2.23811E-03 | 4.56626E-04 | -3.63053E-04 |
| 15 | -0.926914 | -2.1214E-01 | -1.6499E-02 | 2.88844E-02 | -8.46471E-03 | -1.06503E-03 | -1.3413E-04 | 1.53325E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.08 | mm | 0.0152 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
