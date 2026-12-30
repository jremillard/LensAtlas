# Miniature camera lens, 4 elements, 3.28 mm, f/2.9

- lens: US9678310B2/table-5
- source: US9678310B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 2.9
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 4 elements and 8 aspheric surfaces. The focal length is 3.28
mm at f/2.9, with a half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.9 (focal length divided by entrance pupil diameter).
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 0.904212 | 0.430212 | 1.54 / 56.5 | element 1, asphere |
| 3 | 15.379767 | 0.049238 | air | asphere |
| 4 | -3.541585 | 0.154405 | 1.63 / 23.4 | element 2, asphere |
| 5 | 5.812080 | 0.649693 | air | asphere |
| 6 | -1.353189 | 0.266346 | 1.54 / 56.5 | element 3, asphere |
| 7 | -0.986605 | 0.452364 | air | asphere |
| 8 | -6.699546 | 0.305318 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.732706 | 0.199933 | air | asphere |
| 10 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.414 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.25364831 | -7.753118E-02 | 1.2291438E+00 | -7.8086978E+00 | 2.5493056E+01 | -3.9257511E+01 | 1.0109932E+01 | 0 |
| 3 | 549.10111 | -7.7916259E-02 | 1.1580918E+00 | -8.0037672E+00 | -3.2910059E+00 | 4.8825625E+01 | -5.3320887E+01 | 0 |
| 4 | -177.4651 | 3.6184422E-01 | 1.7638199E-01 | -3.3506962E+00 | -1.4906025E+01 | 6.4462794E+01 | -4.4088031E+01 | 0 |
| 5 | 56.802279 | 9.4031723E-01 | -1.7346081E+00 | 4.1298659E+00 | 2.8621841E+00 | -4.0818628E+01 | 8.9829881E+01 | 0 |
| 6 | -3.8980496 | -2.9718521E-01 | -5.1341042E-02 | -1.396285E+00 | -5.5220011E+00 | 1.009691E+01 | 4.2807378E+01 | -9.3219929E+01 |
| 7 | -2.2456465 | -1.5497952E-01 | -1.1631991E-01 | -8.2951567E-01 | 4.9274804E-01 | 1.0709023E+00 | 7.497129E-01 | -1.5027177E+00 |
| 8 | -565.71673 | -5.725547E-01 | 2.1662849E-01 | 4.7834559E-02 | -1.4041772E-02 | -5.6061872E-03 | -8.8286172E-04 | 3.5631882E-04 |
| 9 | -2.4328185 | -5.2468297E-01 | 3.556356E-01 | -1.7762108E-01 | 4.0696121E-02 | 9.3405871E-04 | -1.9104675E-03 | -3.8773448E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.531 for 1.53 / 55.8
  the focal length is 3.284 mm and the rays meet; with the printed ones it is 3.282 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
