# Miniature camera lens, 5 elements, 3.82 mm, f/1.83

- lens: US11561377B2/table-9
- source: US11561377B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.82
- f_number: 1.83
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/1.83, with a
half field of 40.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 370 from surface 1.
- Stop: 0.3481 behind surface 1, as printed in the patent.
- F-number 1.83 (focal length divided by entrance pupil diameter).
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3248 | 0.6195 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.4349 | 0.057 | air | asphere |
| 3 | 43.4166 | 0.23 | 1.67 / 20.4 | element 2, asphere |
| 4 | 4.8811 | 0.3575 | air | asphere |
| 5 | -8.7569 | 0.3978 | 1.55 / 56.1 | element 3, asphere |
| 6 | -13.1005 | 0.4435 | air | asphere |
| 7 | -39.9957 | 0.4868 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6538 | 0.5362 | air | asphere |
| 9 | -2.4206 | 0.318 | 1.54 / 55.9 | element 5, asphere |
| 10 | 2.5104 | 0.3147 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.292E-05 | 6.615E-02 | -4.6876E-01 | 2.2736E+00 | -6.8969E+00 | 1.2919E+01 | -1.4547E+01 | 8.9832E+00 | -2.3594E+00 |
| 2 | 0 | -1.344E-01 | 4.7047E-03 | 8.0047E-01 | -3.1549E+00 | 6.8291E+00 | -8.2702E+00 | 3.6967E+00 | 2.0481E+00 | -2.0223E+00 |
| 3 | 0 | -1.3844E-01 | 3.2083E-01 | -5.9398E-01 | 4.5885E+00 | -2.2225E+01 | 5.8941E+01 | -8.8684E+01 | 7.1681E+01 | -2.4176E+01 |
| 4 | 0 | -1.0155E-02 | 3.4692E-01 | -1.2824E+00 | 9.3958E+00 | -4.4661E+01 | 1.27E+02 | -2.1157E+02 | 1.9151E+02 | -7.214E+01 |
| 5 | 0 | -2.2561E-01 | -3.8804E-01 | 3.5295E+00 | -2.2534E+01 | 8.7795E+01 | -2.1589E+02 | 3.2302E+02 | -2.6889E+02 | 9.577E+01 |
| 6 | 0 | -1.878E-01 | 1.3349E-02 | -4.9723E-01 | 2.2851E+00 | -6.1579E+00 | 1.0014E+01 | -9.6579E+00 | 5.08E+00 | -1.1024E+00 |
| 7 | 0 | 2.1561E-02 | -1.1378E-01 | 1.5602E-01 | -1.8459E-01 | 1.482E-01 | -8.3714E-02 | 3.2072E-02 | -7.0283E-03 | 6.4046E-04 |
| 8 | -1.4917 | 1.0805E-01 | -1.2151E-01 | 1.2601E-01 | -4.2221E-02 | -2.0802E-02 | 2.2542E-02 | -7.9207E-03 | 1.2982E-03 | -8.3679E-05 |
| 9 | 0 | -1.1511E-01 | -1.3559E-02 | 1.2819E-01 | -9.6389E-02 | 3.7414E-02 | -8.7522E-03 | 1.2485E-03 | -1.0055E-04 | 3.5232E-06 |
| 10 | -1 | -2.3965E-01 | 1.5691E-01 | -8.2566E-02 | 3.2736E-02 | -9.3539E-03 | 1.812E-03 | -2.2375E-04 | 1.5977E-05 | -5.0551E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0612 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.669 for 1.67 / 20.4 the focal length is 3.818 mm and the rays meet; with
  the printed ones it is 3.766 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
