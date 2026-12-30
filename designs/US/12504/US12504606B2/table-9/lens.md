# Telephoto lens, 5 elements, 40 mm, f/5.7

- lens: US12504606B2/table-9
- source: US12504606B2
- example: Table 9, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 5.7
- half_field_deg: 4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and electronic
apparatus including the same". It has 5 elements and 4 aspheric surfaces. The focal length is 40 mm
at f/5.7, with a half field of 4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 5.7 (focal length divided by entrance pupil diameter).
- Half field: 4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.255 | 2.3 | 1.58913 / 61.25 | element 1, asphere |
| 2 | -22.62 | 0.05 | air | asphere |
| 3 | -46.064 | 0.7 | 1.75519 / 27.53 | element 2 |
| 4 | 10.944 | 2.163 | air |  |
| 5 | 13.193 | 2.121 | 1.65037 / 21.52 | element 3, asphere |
| 6 | -7.921 | 0.05 | air |  |
| 7 | -9.513 | 0.517 | 1.63492 / 23.89 | element 4, asphere |
| 8 | 15.03 | 0.632 | air |  |
| 9 | 70.792 | 0.8 | 1.5441 / 56.09 | element 5 |
| 10 | 9.69 | 23 | air |  |
| 11 | infinity | 0.11 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.30772 | 2.434049E-04 | 7.214033E-06 | 5.593573E-07 | -4.392295E-08 | 2.605285E-09 | -6.401144E-11 |
| 2 | 0 | 5.458166E-04 | 4.124386E-06 | -8.694089E-07 | 4.095448E-08 | -1.287414E-09 | 0 |
| 5 | 2.01496 | -2.825252E-04 | 1.76671E-05 | -1.080132E-05 | 7.913877E-07 | -4.074319E-08 | 0 |
| 7 | -3.88239 | -7.946509E-04 | -2.850065E-05 | 1.211878E-05 | -4.177154E-07 | -7.901091E-08 | 8.393959E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
