# Wide-angle lens, 5 elements, 2.74 mm, f/2

- lens: US12461337B2/table-1
- source: US12461337B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2
- half_field_deg: 53.62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.74 mm at f/2, with a half field of
53.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 53.62 degrees.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4547 | 0.42 | 1.64 / 20.4 | element 1, asphere |
| 2 | 2.3742 | 0.5992 | air | asphere |
| 3 | infinity | 0.1737 | air | stop |
| 4 | -7.5814 | 0.85 | 1.76 / 49.6 | element 2, asphere |
| 5 | -1.8932 | 0.1 | air | asphere |
| 6 | 69.8641 | 0.4105 | 1.64 / 20.4 | element 3, asphere |
| 7 | 9.9563 | 0.761 | air | asphere |
| 8 | -1.8003 | 0.4393 | 1.64 / 20.4 | element 4, asphere |
| 9 | -1.2369 | 0.1 | air | asphere |
| 10 | 2.6911 | 1.0832 | 1.64 / 20.4 | element 5, asphere |
| 11 | 1.5503 | 0.6482 | air | asphere |
| 12 | infinity | 0.21 | 1.51 / 64.2 | filter or cover glass |
| 13 | infinity | 0.461358 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -13.872 | 4.6857E-02 | -2.5775E-02 | 1.4754E-02 | -1.5748E-02 | 6.7631E-03 | -1.7341E-03 | 1.1275E-04 | 0 | 0 |
| 2 | -7.1125 | 7.8168E-02 | -7.4625E-02 | 1.1961E-01 | -2.7676E-01 | 2.6837E-01 | -1.4138E-01 | 3.4534E-02 | 0 | 0 |
| 4 | 0 | -6.615E-02 | -4.7897E-01 | 5.0662E+00 | -3.668E+01 | 1.5974E+02 | -4.2753E+02 | 6.8733E+02 | -6.1047E+02 | 2.3086E+02 |
| 5 | 0.8424 | 3.4404E-02 | -1.0874E-01 | 2.527E-01 | -6.816E-01 | 1.4169E+00 | -1.9268E+00 | 1.6034E+00 | -7.4507E-01 | 1.4951E-01 |
| 6 | 90 | 1.2258E-02 | -3.1509E-02 | -1.1193E-02 | 1.0014E-01 | -1.4357E-01 | 1.0697E-01 | -4.5524E-02 | 1.0714E-02 | -1.1254E-03 |
| 7 | -90 | -5.028E-02 | 3.7251E-02 | -6.3714E-02 | 5.7012E-02 | -3.5763E-02 | 1.13E-02 | 4.7476E-04 | -1.0784E-03 | 1.4878E-04 |
| 8 | 0.2749 | 1.0583E-01 | 2.7236E-02 | -1.5029E-01 | 2.2508E-01 | -1.3873E-01 | 7.0084E-03 | 3.121E-02 | -1.3008E-02 | 1.5728E-03 |
| 9 | -3.4761 | -7.9232E-02 | 6.5012E-02 | -9.3389E-03 | -9.9382E-02 | 2.0601E-01 | -1.8647E-01 | 8.613E-02 | -1.9445E-02 | 1.6646E-03 |
| 10 | -13.8877 | 4.622E-02 | -1.117E-01 | 1.0417E-01 | -5.814E-02 | 1.7487E-02 | -1.3495E-03 | -8.1729E-04 | 2.6136E-04 | -2.4549E-05 |
| 11 | -0.5984 | -1.7508E-01 | 8.9296E-02 | -5.095E-02 | 2.318E-02 | -7.9602E-03 | 1.9231E-03 | -3.0642E-04 | 2.8756E-05 | -1.2039E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 53.62 deg | 2.5 | mm | 0.05 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.605 for the last distance. There the rays do not meet: they come together
  0.4614 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (2.736 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12.
