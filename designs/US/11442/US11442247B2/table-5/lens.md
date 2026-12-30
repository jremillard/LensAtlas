# Telephoto lens, 6 elements, 2.53 mm, f/2.1

- lens: US11442247B2/table-5
- source: US11442247B2
- example: Table 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.53
- f_number: 2.1
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 11 aspheric surfaces. The focal length is 2.53 mm at f/2.1, with a half field of 60
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.000 | 0.282 | 1.5371 / 59.7 | element 1 |
| 2 | 3.038 | 0.483 | air | asphere |
| 3 | infinity | 0 | air |  |
| 4 | 11.779 | 0.598 | 1.5371 / 59.7 | element 2, asphere |
| 5 | -1.513 | 0.023 | air | asphere |
| 6 | 19.043 | 0.589 | 1.5371 / 59.7 | element 3, asphere |
| 7 | -1.361 | 0.029 | air | asphere |
| 8 | -12.105 | 0.249 | 1.6689 / 21.9 | element 4, asphere |
| 9 | 2.781 | 0.564 | air | asphere |
| 10 | 1.798 | 0.25 | 1.5371 / 59.7 | element 5, asphere |
| 11 | 1.862 | 0.274 | air | asphere |
| 12 | 33.410 | 0.249 | 1.6689 / 21.9 | element 6, asphere |
| 13 | 2.041 | 0.16 | air | asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.0 | filter or cover glass |
| 15 | infinity | 0.458 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.083E-01 | 1.363E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | -1.696E-02 | -2.046E-01 | 1.107E-01 | -8.524E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.491E-02 | -6.05E-01 | 1.153E+00 | -9.687E-01 | 0 | 0 | 0 |
| 6 | 0 | -1.976E-01 | -6.009E-01 | 1.007E+00 | -3.531E-01 | 0 | 0 | 0 |
| 7 | 0 | -1.825E-01 | 2.348E-01 | -2.527E-01 | 1.751E-01 | 0 | 0 | 0 |
| 8 | 0 | 9.946E-02 | 6.89E-02 | -1.368E-01 | 4.217E-02 | 0 | 0 | 0 |
| 9 | 0 | 1.967E-01 | -1.028E-01 | -1.19E-01 | 1.691E-01 | -9.477E-02 | 2.709E-02 | -3.243E-03 |
| 10 | 0 | -2.968E-01 | 1.787E-01 | -2.732E-01 | 3.046E-01 | -1.844E-01 | 5.846E-02 | -7.777E-03 |
| 11 | 0 | -6.406E-02 | -1.332E-01 | 1.154E-01 | -3.298E-02 | -7.078E-03 | 5.075E-03 | -6.568E-04 |
| 12 | 0 | 1.336E-02 | -5.541E-02 | 6.187E-02 | -2.251E-02 | -2.856E-03 | 2.901E-03 | -3.949E-04 |
| 13 | 0 | -2.049E-01 | 7.063E-02 | -1.563E-02 | 1.195E-03 | -5.811E-04 | 2.831E-04 | -3.848E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.53 | mm | 0.0101 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
