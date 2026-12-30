# Miniature camera lens, 6 elements, 1.88 mm, f/2.44

- lens: US10353178B2/table-1
- source: US10353178B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.44
- half_field_deg: 63.505
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ACE SOLUTECH CO., LTD. from the patent "Lens optical system and imaging
device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.88 mm at f/2.44, with a
half field of 63.505 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.44 (focal length divided by entrance pupil diameter).
- Half field: 63.505 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.38858 | 0.2 | 1.53175 / 55.85588 | element 1, asphere |
| 2 | 1.35189 | 0.19965 | air | asphere |
| 3 | 3.12997 | 0.2887 | 1.54410 / 56.09278 | element 2, asphere |
| 4 | -6.21263 | 0 | air | asphere |
| 5 | infinity | 0.14018 | air | stop |
| 6 | 4.60197 | 0.4 | 1.54410 / 56.09278 | element 3, asphere |
| 7 | -1.70570 | 0.05119 | air | asphere |
| 8 | 4.42167 | 0.20425 | 1.65041 / 21.47439 | element 4, asphere |
| 9 | 1.58014 | 0.25963 | air | asphere |
| 10 | -2.26505 | 0.69466 | 1.54410 / 56.09278 | element 5, asphere |
| 11 | -0.65152 | 0.1 | air | asphere |
| 12 | 0.96313 | 0.30677 | 1.63916 / 23.51650 | element 6, asphere |
| 13 | 0.49480 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | 1.51680 / 64.19733 | filter or cover glass |
| 15 | infinity | 0.51659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.3663E-01 | -4.7411E-01 | 4.1424E-01 | -2.6264E-01 | 6.926E-02 | 0 |
| 2 | 0.49242 | 4.4831E-01 | 3.0393E-01 | -5.20069E+00 | 2.448526E+01 | -5.651473E+01 | 5.785727E+01 |
| 3 | -9.53849 | -3.549E-02 | -2.961E-02 | -3.38233E+00 | 1.344525E+01 | -2.845593E+01 | 1.700391E+01 |
| 4 | 0 | -3.6946E-01 | 7.024E-02 | -8.98445E+00 | 7.770318E+01 | -3.0167514E+02 | 4.3410949E+02 |
| 6 | 33.57819 | -1.7827E-01 | -4.2554E-01 | -1.7918E-01 | 1.4665E+00 | 3.79797E+00 | -7.90195E+00 |
| 7 | 1.52801 | -2.6747E-01 | 1.96969E+00 | -8.29799E+00 | 1.694214E+01 | -1.655468E+01 | 6.25737E+00 |
| 8 | 0 | -7.5301E-01 | 1.68773E+00 | -3.47642E+00 | 5.15225E+00 | -3.94199E+00 | 6.0685E-01 |
| 9 | 1.29319 | -5.6758E-01 | 7.0244E-01 | -7.8779E-01 | 5.4562E-01 | -2.6362E-01 | 2.586E-02 |
| 10 | 3.38076 | 2.7235E-01 | -8.416E-02 | -3.5635E-01 | 9.6348E-01 | -8.8125E-01 | 3.2409E-01 |
| 11 | -0.89629 | 5.4443E-01 | -7.2668E-01 | 8.7632E-01 | -8.4386E-01 | 5.8734E-01 | -1.6122E-01 |
| 12 | -10.25915 | 8.289E-02 | -2.3063E-01 | 1.5164E-01 | -5.09E-02 | 9.39E-03 | -7.6E-04 |
| 13 | -4.07853 | -2.992E-02 | -5.333E-02 | 4.139E-02 | -1.489E-02 | 2.69E-03 | -2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
- Table 9 prints an image height IH of 4.85. That is the whole picture: the half is 2.425. Table 7
  prints the full field of 127.01 degrees and the F-number 2.44.
