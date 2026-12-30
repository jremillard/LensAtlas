# Miniature camera lens, 6 elements, 3.4819 mm, f/1.8439

- lens: US10838174B2/table-2
- source: US10838174B2
- example: Table 1, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4819
- f_number: 1.8439
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD. from the patent "Miniature imaging lens".
It has 6 elements and 11 aspheric surfaces. The focal length is 3.4819 mm at f/1.8439.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.374 behind surface 1, as printed in the patent.
- F-number 1.8439 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3498 | 0.6248 | 1.54 / 56 | element 1, asphere |
| 2 | 5.7551 | 0.0783 | air | asphere |
| 3 | 5.6379 | 0.2037 | 1.66 / 20.4 | element 2, asphere |
| 4 | 2.7124 | 0.2563 | air | asphere |
| 5 | 31.0736 | 0.3219 | 1.54 / 56 | element 3, asphere |
| 6 | -6.0826 | 0.109 | air | asphere |
| 7 | -4.1489 | 0.2299 | 1.66 / 20.4 | element 4 |
| 8 | -11.5835 | 0.3089 | air | asphere |
| 9 | 6.8446 | 0.5619 | 1.54 / 56 | element 5, asphere |
| 10 | -1.4302 | 0.1874 | air | asphere |
| 11 | -3.4868 | 0.3507 | 1.53 / 55.7 | element 6, asphere |
| 12 | 1.2909 | 0.2 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.5071 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1167 | -2.772E-02 | 1.871E-01 | -9.852E-01 | 2.968E+00 | -5.391E+00 | 5.671E+00 | -3.193E+00 | 7.264E-01 | 0 |
| 2 | 32.1128 | -1.907E-01 | 2.189E-01 | 1.235E-01 | -1.88E+00 | 5.518E+00 | -8.768E+00 | 7.315E+00 | -2.516E+00 | 0 |
| 3 | 26.5986 | -2.928E-01 | 5.555E-01 | -2.752E-01 | -7.514E-01 | 2.069E+00 | -2.773E+00 | 2.344E+00 | -9.292E-01 | 0 |
| 4 | 8.0536 | -1.67E-01 | 6.926E-02 | 1.898E+00 | -8.152E+00 | 1.673E+01 | -1.69E+01 | 5.076E+00 | 2.63E+00 | 0 |
| 5 | 0 | -9.649E-02 | -1.962E-01 | -4.647E-01 | 5.231E+00 | -2.293E+01 | 5.244E+01 | -6.273E+01 | 3.121E+01 | 0 |
| 6 | 0 | -1.05E-02 | 1.376E-01 | -1.74E+00 | 5.385E+00 | -1.042E+01 | 1.245E+01 | -8.507E+00 | 2.666E+00 | 0 |
| 8 | 66.8487 | -1.143E-01 | 1.064E-01 | -2.557E-01 | 4.985E-01 | -3.524E-01 | 4.157E-02 | 4.925E-02 | -1.522E-02 | 0 |
| 9 | 10 | 2.886E-02 | -1.037E-01 | 1.782E-01 | -6.861E-01 | 1.128E+00 | -1.036E+00 | 5.369E-01 | -1.423E-01 | 1.476E-02 |
| 10 | -17.0955 | -1.152E-01 | 6.697E-01 | -1.229E+00 | 1.173E+00 | -6.967E-01 | 2.546E-01 | -5.141E-02 | 4.342E-03 | 0 |
| 11 | 0.5651 | -1.026E-01 | 4.37E-02 | -1.776E-03 | 6.089E-04 | -8.778E-04 | 2.104E-04 | -1.541E-05 | 0 | 0 |
| 12 | -11.1245 | -1.137E-01 | 5.195E-02 | -2.151E-02 | 7.967E-03 | -2.096E-03 | 2.956E-04 | -1.625E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4819 | mm | 0.0631 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.531 for 1.53 / 55.7,
  1.544 for 1.54 / 56, 1.661 for 1.66 / 20.4 the focal length is 3.478 mm and the rays meet; with
  the printed ones it is 3.542 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
