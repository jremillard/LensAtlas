# Camera lens, 10 elements, 11.8 mm, f/2.8

- lens: US12416787B2/table-23
- source: US12416787B2
- example: Table 22, TABLE-US-00023 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.8
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 10 elements and 12 aspheric surfaces. The focal length is 11.8 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.6 | 1.717 / 29.5 | element 1 |
| 2 | infinity | -3.6 | 1.717 / 29.5 | element 2 |
| 3 | infinity | -2.5 | air |  |
| 4 | -31.793 | 0.62 | 1.544 / 56 | element 3, asphere |
| 5 | 11.985 | 0.22 | air | asphere |
| 6 | 7.385 | 0.92 | 1.846 / 23.7 | element 4 |
| 7 | 8.527 | 9.221 | air |  |
| 8 | 5.61157 | 1.88 | 1.497 / 81.5 | element 5, asphere |
| 9 | -28.71067 | 0.65 | air | asphere |
| 10 | 34.03522 | 0.738 | 1.544 / 56 | element 6, asphere |
| 11 | 134.02720 | 0.686 | air | asphere |
| 12 | -11.15840 | 0.58 | 1.846 / 23.7 | element 7 |
| 13 | -76.52858 | 0.287 | air |  |
| 14 | -56.82152 | 1.088 | 1.535 / 56 | element 8, asphere |
| 15 | -7.54499 | 5.192 | air | asphere |
| 16 | -12.58473 | 1.42 | 1.66 / 20.4 | element 9, asphere |
| 17 | -7.361 | 0.52 | air | asphere |
| 18 | -11.08049 | 0.72 | 1.535 / 56 | element 10, asphere |
| 19 | 7.56842 | 2.638 | air | asphere |
| 20 | infinity | 0.21 | 1.516 / 64.1 | filter or cover glass |
| 21 | infinity | 0.652 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 59.637026 | -4.829E-04 | 1.483E-04 | 4.264E-05 | -3.796E-05 | 1.157E-05 | -1.897E-06 | 1.777E-07 | -8.98E-09 | 1.905E-10 |
| 5 | -40.15146 | 2.249E-03 | -1.252E-04 | 4.035E-05 | -2.639E-05 | 8.3E-06 | -1.392E-06 | 1.314E-07 | -6.627E-09 | 1.392E-10 |
| 8 | 0.2781084 | 9.063E-05 | 2.678E-05 | -1.37E-05 | 1.171E-06 | -6.986E-08 | 0 | 0 | 0 | 0 |
| 9 | -99 | 1.113E-03 | -4.196E-06 | -2.184E-06 | -1.316E-06 | 6.189E-08 | 0 | 0 | 0 | 0 |
| 10 | 99.000001 | 5.536E-04 | 1.31E-05 | -1.526E-04 | -2.008E-05 | 2.7E-05 | -7.109E-06 | 8.916E-07 | -5.658E-08 | 1.473E-09 |
| 11 | 99 | 2.191E-03 | -2.68E-04 | -4.63E-04 | 8.244E-05 | 1.609E-05 | -7.556E-06 | 1.098E-06 | -7.394E-08 | 1.967E-09 |
| 14 | 99 | 7.573E-03 | -2.404E-03 | 6.382E-04 | -3.669E-04 | 1.298E-04 | -2.516E-05 | 2.676E-06 | -1.441E-07 | 3.016E-09 |
| 15 | -4.926851 | 4.857E-03 | -1.829E-03 | 9.041E-04 | -5.005E-04 | 1.687E-04 | -3.369E-05 | 3.954E-06 | -2.53E-07 | 6.859E-09 |
| 16 | -0.490063 | 4.833E-03 | -1.07E-03 | 1.79E-03 | -1.282E-03 | 5.315E-04 | -1.366E-04 | 2.159E-05 | -1.923E-06 | 7.392E-08 |
| 17 | -70.2403 | -2.077E-02 | 1.326E-02 | -5.22E-03 | 1.79E-03 | -5.855E-04 | 1.52E-04 | -2.562E-05 | 2.412E-06 | -9.617E-08 |
| 18 | -76.18155 | -3.727E-02 | 1.414E-02 | -5.002E-03 | 2.38E-03 | -1.335E-03 | 4.929E-04 | -1.031E-04 | 1.133E-05 | -5.126E-07 |
| 19 | -99 | 9.933E-05 | -7.373E-03 | 5.791E-03 | -2.499E-03 | 5.979E-04 | -6.848E-05 | 5.693E-07 | 6.229E-07 | -4.214E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.8 | mm | 0.0549 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 5.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
