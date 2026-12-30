# Miniature camera lens, 5 elements, 3.607 mm, f/7.63

- lens: US12742914B2/table-13
- source: US12742914B2
- example: Table 13, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.607
- f_number: 7.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.607 mm at f/7.63.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7526 | 0.8 | 1.543 / 56 | element 1, asphere |
| 2 | -46.3907 | 0.0238 | air | asphere |
| 3 | 11.6472 | 0.23 | 1.657 / 20.4 | element 2, asphere |
| 4 | 3.7555 | 0.2227 | air | asphere |
| 5 | infinity | 0.1 | 1.516 / 64.2 |  |
| 6 | infinity | 0.28 | 1.548 / 30 |  |
| 7 | infinity | 0.02 | 1.529 / 65.4 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | 57.3964 | 0.3884 | 1.534 / 55.7 | element 3, asphere |
| 10 | -9.247 | 0.1422 | air | asphere |
| 11 | 14.178 | 0.45 | 1.647 / 21.5 | element 4, asphere |
| 12 | 4.3684 | 0.2809 | air | asphere |
| 13 | 1.0053 | 0.537 | 1.534 / 55.7 | element 5, asphere |
| 14 | 0.8126 | 0.5103 | air | asphere |
| 15 | infinity | 0.21 | air | stop |
| 16 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.44955 | -0.066593 | -0.43861 | 52.571 | -1205.7 | 1.5E+04 | -1.1939E+05 |
| 2 | -31.007 | -0.25123 | -0.48023 | 9.4595 | -4.1833 | -869.41 | 9304.7 |
| 3 | -99 | -0.23753 | 2.9966 | -74.907 | 1250.4 | -1.3184E+04 | 9.2722E+04 |
| 4 | 8.953 | -0.063115 | 2.0688 | -28.283 | 249.96 | -1487.3 | 6193.9 |
| 9 | 99 | 0.034175 | -0.41885 | 2.502 | -13.731 | 56.006 | -154.68 |
| 10 | -52.072 | 0.232 | 0.34161 | -5.7029 | 21.391 | -48.098 | 76.326 |
| 11 | 59.962 | 0.30403 | 0.34949 | -3.6233 | 10.068 | -17.472 | 21.524 |
| 12 | -7.1919 | -0.30742 | 1.7875 | -4.345 | 6.3131 | -6.2083 | 4.3509 |
| 13 | -2.5706 | -0.73736 | 1.3525 | -1.7996 | 1.6389 | -1.0444 | 0.46397 |
| 14 | -0.96123 | -0.84241 | 1.1634 | -1.3293 | 1.1176 | -0.68547 | 0.30879 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.607 | mm | 0.0144 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
