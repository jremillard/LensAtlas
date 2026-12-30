# Miniature camera lens, 4 elements, 2.81 mm, f/1.99

- lens: US11112589B2/table-7
- source: US11112589B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.81
- f_number: 1.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.81 mm at f/1.99.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- F-number 1.99 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.27.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6458 | 0.4128 | 1.53 / 55.8 | element 1, asphere |
| 2 | 7.3009 | 0.0314 | air | asphere |
| 3 | infinity | 0.515 | air | stop |
| 4 | -8.0511 | 0.2683 | 1.53 / 55.8 | element 2, asphere |
| 5 | -11.8326 | 0.3694 | air | asphere |
| 6 | -0.7883 | 0.4249 | 1.62 / 23.5 | element 3, asphere |
| 7 | -0.8132 | 0.035 | air | asphere |
| 8 | 1.4629 | 0.8 | 1.62 / 23.5 | element 4, asphere |
| 9 | 1.1992 | 0.4439 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 11 | infinity | 0.6621 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.7124 | -6.654E-03 | -1.8292E-02 | 3.9677E-01 | -3.1421E+00 | 8.5995E+00 | -1.1053E+01 | 5.2538E+00 |
| 2 | 54.0698 | -4.1259E-03 | -1.4651E+00 | 1.1714E+01 | -5.4758E+01 | 1.3997E+02 | -1.8591E+02 | 1.0002E+02 |
| 4 | 98.4162 | -2.2706E-01 | -5.8956E-02 | -2.7092E+00 | 1.4086E+01 | -3.5542E+01 | 4.3923E+01 | -1.9934E+01 |
| 5 | 97.6404 | -7.9E-02 | -1.5715E-01 | -1.5687E+00 | 7.0711E+00 | -1.4368E+01 | 1.4449E+01 | -5.5058E+00 |
| 6 | -0.6907 | 6.8075E-01 | -1.5533E+00 | 2.2973E+00 | -2.253E+00 | 1.4744E+00 | -1.2067E-01 | -2.831E-01 |
| 7 | -2.4655 | -1.6318E-01 | -1.5158E-01 | 6.9222E-01 | -1.6343E+00 | 2.1927E+00 | -1.361E+00 | 3.0994E-01 |
| 8 | -0.6677 | -2.5669E-01 | 1.7332E-01 | -8.5329E-02 | 2.791E-02 | -5.9548E-03 | 7.4489E-04 | -4.1371E-05 |
| 9 | -6.9793 | -5.467E-02 | 2.5672E-02 | -7.7073E-03 | 1.9548E-03 | -5.0207E-04 | 8.0995E-05 | -5.3194E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.024 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2 the focal length is
  2.792 mm and the rays meet; with the printed ones it is 2.792 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, none, 3, 4,
  5, 6, 7, 8, 9, 10.
