# Miniature camera lens, 6 elements, 5.06 mm, f/2.69

- lens: US11112584B2/table-19
- source: US11112584B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 2.69
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.06 mm at f/2.69, with a half field
of 32.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4181 behind surface 1, as printed in the patent.
- F-number 2.69 (focal length divided by entrance pupil diameter).
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2376 | 0.6575 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.4074 | 0.1688 | air | asphere |
| 3 | 10.2876 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.5282 | 0.2814 | air | asphere |
| 5 | 24.9043 | 0.26 | 1.55 / 56.1 | element 3, asphere |
| 6 | 34.8772 | 0.6813 | air | asphere |
| 7 | -26.4672 | 0.604 | 1.64 / 23.5 | element 4, asphere |
| 8 | -3.6136 | 0.1177 | air | asphere |
| 9 | -1.8958 | 0.24 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.8142 | 0.3186 | air | asphere |
| 11 | -3.3756 | 0.33 | 1.54 / 55.9 | element 6, asphere |
| 12 | 403.0474 | 0.0915 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.251 | 4.1729E-01 | -6.0072E-01 | 1.2598E+00 | -1.9951E+00 | 1.8297E+00 | -7.6431E-03 | -1.8445E+00 | 1.7291E+00 | -5.2854E-01 |
| 2 | -15.077 | -5.9902E-02 | 2.7269E-01 | -1.2241E+00 | 4.6967E+00 | -1.1055E+01 | 1.5439E+01 | -1.2025E+01 | 4.3081E+00 | -3.3573E-01 |
| 3 | 99 | -1.2327E-01 | 3.6564E-01 | 1.4514E-01 | -1.3256E+00 | -1.5091E+00 | 1.8089E+01 | -4.4707E+01 | 4.9102E+01 | -2.091E+01 |
| 4 | 2.0904 | -6.3501E-02 | 1.0513E+00 | -7.1243E+00 | 5.555E+01 | -2.8161E+02 | 9.0313E+02 | -1.773E+03 | 1.948E+03 | -9.1798E+02 |
| 5 | 56.2251 | -1.8212E-01 | 1.1209E-01 | 1.0767E+00 | -6.0259E+00 | 2.2437E+01 | -5.2286E+01 | 7.2002E+01 | -5.3637E+01 | 1.6693E+01 |
| 6 | -92.0265 | -1.6491E-01 | 3.263E-01 | -1.1371E+00 | 5.3115E+00 | -1.5665E+01 | 2.974E+01 | -3.534E+01 | 2.3594E+01 | -6.696E+00 |
| 7 | 99 | -2.8536E-02 | -2.9795E-01 | 7.7049E-01 | -1.2222E+00 | 1.2517E+00 | -7.9618E-01 | 3.0536E-01 | -6.5222E-02 | 5.9811E-03 |
| 8 | -0.3197 | 2.6581E-01 | -1.0126E+00 | 1.6092E+00 | -1.4657E+00 | 7.8021E-01 | -2.3387E-01 | 3.5044E-02 | -1.5781E-03 | -9.4154E-05 |
| 9 | -1.258 | 5.0875E-01 | -1.4418E+00 | 2.1597E+00 | -1.9236E+00 | 1.0235E+00 | -3.1535E-01 | 5.0679E-02 | -2.8755E-03 | -9.252E-05 |
| 10 | -46.5903 | 6.9947E-02 | -3.3203E-03 | -1.4995E-01 | 1.868E-01 | -1.1864E-01 | 4.465E-02 | -9.941E-03 | 1.2043E-03 | -6.1007E-05 |
| 11 | -4.1866 | -1.2007E-01 | 5.2665E-01 | -8.9675E-01 | 7.8275E-01 | -4.0383E-01 | 1.2778E-01 | -2.4347E-02 | 2.5658E-03 | -1.15E-04 |
| 12 | 48.5845 | -1.2881E-01 | 2.6322E-01 | -3.4318E-01 | 2.406E-01 | -9.9945E-02 | 2.5624E-02 | -4.0092E-03 | 3.5262E-04 | -1.3391E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0222 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.639 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.064 mm and the rays meet; with
  the printed ones it is 5.076 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
