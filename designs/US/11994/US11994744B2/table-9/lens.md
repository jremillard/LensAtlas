# Telephoto lens, 7 elements, 46.5 mm, f/3.44

- lens: US11994744B2/table-9
- source: US11994744B2
- example: Table 9, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.5
- f_number: 3.44
- half_field_deg: 4.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 10 aspheric surfaces. The focal length is 46.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 3.44 (focal length divided by entrance pupil diameter).
- Half field: 4.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8 | 1.519 / 64.2 | element 1 |
| 2 | infinity | 8 | 1.519 / 64.2 | element 2 |
| 3 | infinity | 11 | air |  |
| 4 | 13.49 | 4.25 | 1.537 / 55.7 | element 3, asphere |
| 5 | -13.00 | 1.439 | air | asphere |
| 6 | -6.29 | 0.6 | 1.621 / 26.0 | element 4, asphere |
| 7 | -80.4985 | 0.546 | air | asphere |
| 8 | 36.0447 | 2.486 | 1.680 / 19.2 | element 5, asphere |
| 9 | -21.7129 | 0.918 | air | asphere |
| 10 | -6.53 | 1.185 | 1.642 / 23.9 | element 6, asphere |
| 11 | -9.96 | 0.025 | air | asphere |
| 12 | -12.00 | 0.702 | 1.571 / 37.4 | element 7, asphere |
| 13 | -11.90 | 1.02 | air | asphere |
| 14 | infinity | 0.11 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 32.901 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -1.926415 | -3.458809E-04 | 6.839703E-05 | -5.89742E-06 | 3.367439E-07 | -1.478965E-08 | 4.693708E-10 | -9.546222E-12 | 1.086785E-13 | -5.229203E-16 |
| 5 | 0 | -1.365129E-03 | 3.98286E-04 | -3.887428E-05 | 2.034126E-06 | -6.374928E-08 | 1.253787E-09 | -1.56592E-11 | 1.205625E-13 | -4.675532E-16 |
| 6 | 0 | 3.048769E-03 | -5.601346E-05 | 9.025745E-06 | -2.154679E-06 | 2.11775E-07 | -1.062136E-08 | 2.944032E-10 | -4.316113E-12 | 2.630149E-14 |
| 7 | 0 | 3.215854E-03 | -8.654884E-04 | 1.322561E-04 | -1.323203E-05 | 8.662546E-07 | -3.650093E-08 | 9.498587E-10 | -1.385081E-11 | 8.640705E-14 |
| 8 | 0 | -1.389071E-03 | 1.797932E-05 | 2.224101E-05 | -4.829092E-06 | 4.434618E-07 | -2.232732E-08 | 6.436439E-10 | -9.988304E-12 | 6.490409E-14 |
| 9 | 0 | -3.836079E-03 | 7.010265E-04 | -6.567979E-05 | 2.103576E-06 | 1.156794E-07 | -1.364344E-08 | 5.403891E-10 | -1.004054E-11 | 7.306798E-14 |
| 10 | 0 | -2.36374E-03 | 6.570948E-04 | -8.000873E-05 | 7.189335E-06 | -4.582154E-07 | 1.889576E-08 | -4.640596E-10 | 6.08989E-12 | -3.270233E-14 |
| 11 | 0 | 2.304568E-04 | 2.044147E-04 | -5.660216E-05 | 7.24139E-06 | -5.320699E-07 | 2.376956E-08 | -6.374257E-10 | 9.420963E-12 | -5.892389E-14 |
| 12 | 0 | 2.771085E-04 | 4.101756E-05 | -2.521864E-05 | 4.222455E-06 | -3.088618E-07 | 1.25496E-08 | -3.080387E-10 | 4.442056E-12 | -2.939438E-14 |
| 13 | 0 | 5.114974E-04 | -2.003331E-05 | 6.734665E-06 | 1.717765E-07 | -4.363404E-08 | 2.101975E-09 | -5.576495E-11 | 1.014623E-12 | -9.68558E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.5 | mm | 0.186 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.9 deg | 4 | mm | 0.04 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
