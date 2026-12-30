# Wide-angle lens, 4 elements, 2.07 mm

- lens: US11073678B2/table-19
- source: US11073678B2
- example: Table 19, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- half_field_deg: 48.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.07 mm, with a half field of 48.98
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 48.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.7379 | 0.5871 | 1.64 / 23.5 | element 1, asphere |
| 2 | -3.2131 | 0.6018 | air | asphere |
| 3 | infinity | 0.0889 | air | stop |
| 4 | -7.2264 | 0.7187 | 1.55 / 56.1 | element 2, asphere |
| 5 | -0.9828 | 0.2942 | air | asphere |
| 6 | -0.9562 | 1.0286 | 1.55 / 56.1 | element 3, asphere |
| 7 | -0.7466 | 0.05 | air | asphere |
| 8 | 1.8371 | 0.5102 | 1.67 / 20.4 | element 4, asphere |
| 9 | 0.7099 | 0.3105 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.5527 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -23.3304 | 4.7508E-02 | -2.3724E-02 | 7.3202E-03 | -1.1078E-03 | 6.2072E-05 | 0 | 0 |
| 2 | -35.6759 | 2.304E-02 | -1.6866E-02 | 8.5915E-03 | -1.8247E-03 | 5.2246E-05 | 1.7201E-05 | 0 |
| 4 | 18.9378 | -2.4388E-01 | 1.8928E+00 | -2.0612E+01 | 1.0857E+02 | -2.8229E+02 | 2.6782E+02 | 0 |
| 5 | 0 | 1.5537E-01 | 4.1888E-01 | -3.1657E+00 | 1.1137E+01 | -2.4321E+01 | 3.0163E+01 | -1.6886E+01 |
| 6 | 0 | 6.0416E-01 | -4.641E-01 | 2.7616E-01 | 2.9481E-01 | -3.9695E-01 | 3.0777E-01 | -7.3135E-02 |
| 7 | -3.1911 | -1.6516E-01 | 7.7029E-02 | 4.7889E-02 | -1.995E-01 | 1.7413E-01 | -4.6544E-02 | 0 |
| 8 | -3.2837 | -2.9937E-01 | 1.5168E-01 | -1.3671E-01 | 5.654E-02 | -5.3485E-03 | -7.9041E-04 | 0 |
| 9 | -4.9882 | -1.2502E-01 | 3.2407E-02 | -7.1373E-03 | 7.3659E-04 | -3.126E-05 | 4.5765E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.0202 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.98 deg | 2.35 | mm | 0.047 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 2.075 mm and the rays meet; with
  the printed ones it is 2.055 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
