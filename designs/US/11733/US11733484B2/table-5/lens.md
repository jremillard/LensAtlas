# Miniature camera lens, 6 elements, 3.8 mm, f/2.24

- lens: US11733484B2/table-5
- source: US11733484B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.8
- f_number: 2.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length is 3.8
mm at f/2.24.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 3.
- F-number 2.24 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.52 / 64.2 | element 1 |
| 2 | infinity | 0.5 | air |  |
| 3 | infinity | -0.2968 | air | stop |
| 4 | 1.3449 | 0.5065 | 1.55 / 56.1 | element 2, asphere |
| 5 | 5.9586 | 0.045 | air | asphere |
| 6 | 34.8684 | 0.2312 | 1.68 / 19.2 | element 3, asphere |
| 7 | 4.5959 | 0.3576 | air | asphere |
| 8 | 25.4397 | 0.2541 | 1.55 / 56.1 | element 4, asphere |
| 9 | 8.6256 | 0.4158 | air | asphere |
| 10 | -48.9899 | 0.4976 | 1.55 / 56.1 | element 5, asphere |
| 11 | -2.2664 | 0.8376 | air | asphere |
| 12 | 3.1457 | 0.32 | 1.54 / 55.9 | element 6, asphere |
| 13 | 1.0189 | 0.2921 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -1.5055 | 6.2319E-02 | 4.1416E-01 | -3.6853E+00 | 2.0344E+01 | -6.8618E+01 | 1.4325E+02 | -1.8055E+02 | 1.2573E+02 | -3.7186E+01 |
| 5 | 17.9285 | -1.638E-01 | -2.678E-02 | 3.2074E+00 | -2.0832E+01 | 7.829E+01 | -1.8615E+02 | 2.6634E+02 | -2.0568E+02 | 6.5099E+01 |
| 6 | -99 | -1.5739E-01 | 3.0344E-01 | 1.6982E+00 | -1.3335E+01 | 5.1186E+01 | -1.2371E+02 | 1.8112E+02 | -1.4237E+02 | 4.5328E+01 |
| 7 | 17.1731 | -4.985E-02 | 3.5388E-01 | -9.8071E-01 | 6.4661E+00 | -3.397E+01 | 1.0442E+02 | -1.8383E+02 | 1.7482E+02 | -6.9139E+01 |
| 8 | -99 | -4.4044E-01 | 1.6204E+00 | -1.3795E+01 | 7.4868E+01 | -2.5979E+02 | 5.6797E+02 | -7.5824E+02 | 5.6368E+02 | -1.7757E+02 |
| 9 | -99 | -3.6857E-01 | 9.7481E-01 | -5.6509E+00 | 2.1974E+01 | -5.5702E+01 | 9.0026E+01 | -8.9431E+01 | 4.9789E+01 | -1.1807E+01 |
| 10 | -99 | -1.2461E-01 | 2.4115E-01 | -8.0189E-01 | 1.8433E+00 | -2.6255E+00 | 2.3135E+00 | -1.2416E+00 | 3.7259E-01 | -4.778E-02 |
| 11 | -14.478 | -2.2942E-01 | 3.4985E-01 | -5.3907E-01 | 7.0741E-01 | -5.7311E-01 | 2.7674E-01 | -7.93E-02 | 1.2632E-02 | -8.7E-04 |
| 12 | -96.5404 | -5.3837E-01 | 4.3729E-01 | -2.0672E-01 | 6.8654E-02 | -1.633E-02 | 2.691E-03 | -2.9E-04 | 1.8E-05 | -5E-07 |
| 13 | -8.4789 | -2.3581E-01 | 1.7343E-01 | -8.687E-02 | 3.0706E-02 | -7.6E-03 | 1.272E-03 | -1.4E-04 | 8.24E-06 | -2.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.109 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.678 for 1.68 / 19.2 the focal length is 3.813 mm and the rays meet; with
  the printed ones it is 3.744 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10, 11, 12, 17, 18.
