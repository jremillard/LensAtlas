# Camera lens, 10 elements, 23.69 mm, f/2.05

- lens: US10416410B2/example-2
- source: US10416410B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.69
- f_number: 2.05
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 23.69 mm at f/2.05, with a half field of 33
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.28774 | 1.2 | 1.58913 / 61.13 | element 1 |
| 2 | 12.94817 | 7.405 | air |  |
| 3 | 19.4671 | 5.594 | 1.66672 / 48.32 | element 2 |
| 4 | -18.92916 | 0.9 | 1.48749 / 70.24 | element 3 |
| 5 | 85.93793 | 3.917 | air |  |
| 6 | infinity | 3.8 | air | stop |
| 7 | -57.14426 | 1.6 | 1.68893 / 31.08 | element 4, asphere |
| 8 | 121.1352 | 0.7 | air | asphere |
| 9 | 328.3835 | 3.01 | 1.7725 / 49.6 | element 5 |
| 10 | -12.49994 | 1.21 | 1.74 / 28.3 | element 6 |
| 11 | 23.30714 | 5 | 1.883 / 40.76 | element 7 |
| 12 | -16.9808 | 2.664 | air |  |
| 13 | -21.35737 | 1.9 | 1.6935 / 53.2 | element 8, asphere |
| 14 | -173.17679 | 5.359 | air | asphere |
| 15 | infinity | 1.26 | 1.51823 / 58.9 | element 9 |
| 16 | 54.97426 | 3.421 | 1.8515 / 40.78 | element 10 |
| 17 | -283.37615 | 13.204 | air |  |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -8.1586517E-05 | -1.7029256E-05 | 1.3073737E-06 | -3.7666313E-07 | -2.6576593E-08 | 1.42807E-09 | 2.682043E-10 |
| 8 | 0 | -9.6902953E-05 | 1.1616329E-04 | -8.8161201E-06 | 1.0049367E-06 | 1.2229448E-07 | -2.0060995E-09 | -1.5149993E-09 |
| 13 | 0 | 2.5198686E-04 | -5.5304541E-05 | 1.427582E-04 | -6.5769951E-05 | 2.3543672E-05 | -4.2840366E-06 | -5.4270367E-07 |
| 14 | 0 | 4.5273507E-04 | -3.4426008E-04 | 2.4060323E-04 | -2.1041552E-05 | -1.8282856E-05 | 5.3107898E-06 | 3.7522709E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 7 | 8.9832531E-13 | -5.9473705E-12 | -1.1251456E-12 | -1.3657073E-13 | -1.0992969E-14 | 5.1737552E-17 | 2.4114718E-16 |
| 8 | -2.1366303E-10 | -9.8720849E-12 | 1.2284589E-12 | 3.2103385E-13 | 4.3875888E-14 | 3.388696E-15 | -1.5310723E-16 |
| 13 | 3.7919154E-07 | -3.7105397E-08 | -8.3836956E-09 | 1.7699125E-09 | 3.695669E-11 | -2.9861375E-11 | 9.9679665E-13 |
| 14 | -2.0232097E-07 | 2.0090619E-08 | 2.7056878E-09 | -5.2930612E-10 | -4.3270673E-12 | 5.4637676E-12 | -1.896844E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 7 | 4.0537675E-17 | 4.8177968E-18 | 3.4156492E-20 | -1.0516332E-19 |
| 8 | -9.2782594E-17 | -1.5673953E-17 | -1.5374965E-18 | 3.9119462E-19 |
| 13 | 2.2798919E-13 | -1.3533079E-14 | -6.7579132E-16 | 5.0852217E-17 |
| 14 | -2.3303956E-14 | 1.3738644E-15 | 2.71375E-17 | -2.3406678E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.69 | mm | 0.0948 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
