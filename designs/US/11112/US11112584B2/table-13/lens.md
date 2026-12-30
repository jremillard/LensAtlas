# Miniature camera lens, 6 elements, 5.07 mm, f/2.69

- lens: US11112584B2/table-13
- source: US11112584B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.07
- f_number: 2.69
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.07 mm at f/2.69, with a half field
of 32.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4162 behind surface 1, as printed in the patent.
- F-number 2.69 (focal length divided by entrance pupil diameter).
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2518 | 0.6526 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.5758 | 0.1704 | air | asphere |
| 3 | 16.2359 | 0.4 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.8215 | 0.1794 | air | asphere |
| 5 | -342.9639 | 0.26 | 1.55 / 56.1 | element 3, asphere |
| 6 | -52.0815 | 0.7081 | air | asphere |
| 7 | -14.3838 | 0.7173 | 1.64 / 23.5 | element 4, asphere |
| 8 | -3.4715 | 0.1025 | air | asphere |
| 9 | -1.8885 | 0.24 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.0711 | 0.107 | air | asphere |
| 11 | -3.6604 | 0.33 | 1.54 / 55.9 | element 6, asphere |
| 12 | 9.8878 | 0.2356 | air | asphere |
| 13 | infinity | 0.13 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.4302 | 4.1028E-01 | -5.635E-01 | 1.0135E+00 | -1.0689E+00 | -3.2971E-01 | 3.1762E+00 | -4.7521E+00 | 3.232E+00 | -8.6584E-01 |
| 2 | -22.9054 | -3.6153E-02 | 2.7066E-01 | -1.9148E+00 | 9.52E+00 | -2.918E+01 | 5.5731E+01 | -6.484E+01 | 4.2096E+01 | -1.1728E+01 |
| 3 | 99 | -5.5216E-02 | -1.0718E-01 | 2.3877E+00 | -1.3352E+01 | 4.4719E+01 | -9.5079E+01 | 1.2488E+02 | -9.2736E+01 | 2.9805E+01 |
| 4 | -1.3684 | -1.7766E-02 | 9.5762E-01 | -9.959E+00 | 8.8567E+01 | -4.9501E+02 | 1.7468E+03 | -3.7645E+03 | 4.5174E+03 | -2.3089E+03 |
| 5 | -99 | -1.5866E-01 | -1.2947E-02 | 3.8271E-01 | 5.8192E+00 | -4.65E+01 | 1.6324E+02 | -3.1112E+02 | 3.1058E+02 | -1.2688E+02 |
| 6 | -99 | -1.3259E-01 | 3.2935E-01 | -1.5618E+00 | 7.4177E+00 | -2.1511E+01 | 3.9349E+01 | -4.4515E+01 | 2.8089E+01 | -7.491E+00 |
| 7 | 66.0685 | -3.4061E-02 | -1.5579E-01 | 3.9904E-01 | -6.411E-01 | 6.2964E-01 | -3.584E-01 | 1.1548E-01 | -1.9347E-02 | 1.265E-03 |
| 8 | -0.2991 | 3.1771E-01 | -9.0559E-01 | 1.1588E+00 | -8.5248E-01 | 3.6609E-01 | -8.7587E-02 | 9.9714E-03 | -1.9369E-04 | -3.6477E-05 |
| 9 | -1.6634 | 3.5262E-01 | -7.3595E-01 | 6.7514E-01 | -2.563E-01 | -3.512E-02 | 7.1664E-02 | -2.7753E-02 | 4.7855E-03 | -3.1943E-04 |
| 10 | -17.0609 | -1.0575E-01 | 5.1565E-01 | -8.088E-01 | 6.5761E-01 | -3.1953E-01 | 9.6073E-02 | -1.7503E-02 | 1.7683E-03 | -7.5933E-05 |
| 11 | -14.0191 | 2.4819E-03 | 2.622E-02 | -5.7806E-02 | 4.2506E-02 | -1.861E-02 | 5.3255E-03 | -9.5436E-04 | 9.5727E-05 | -4.072E-06 |
| 12 | -99 | 3.0495E-02 | -1.9229E-01 | 1.9233E-01 | -1.0055E-01 | 3.1615E-02 | -6.1539E-03 | 7.2058E-04 | -4.6044E-05 | 1.2169E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.07 | mm | 0.0244 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.071 mm and the rays meet; with
  the printed ones it is 5.088 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
