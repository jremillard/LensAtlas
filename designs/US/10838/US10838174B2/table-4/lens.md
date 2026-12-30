# Miniature camera lens, 6 elements, 3.5301 mm, f/1.8628

- lens: US10838174B2/table-4
- source: US10838174B2
- example: Table 3, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5301
- f_number: 1.8628
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD. from the patent "Miniature imaging lens".
It has 6 elements and 11 aspheric surfaces. The focal length is 3.5301 mm at f/1.8628.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.388 behind surface 1, as printed in the patent.
- F-number 1.8628 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3129 | 0.6273 | 1.54 / 56 | element 1, asphere |
| 2 | 6.1485 | 0.0752 | air | asphere |
| 3 | 5.6859 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 4 | 2.5220 | 0.2246 | air | asphere |
| 5 | 85.1283 | 0.2917 | 1.54 / 56 | element 3, asphere |
| 6 | -4.7631 | 0.079 | air | asphere |
| 7 | -4.4648 | 0.2307 | 1.66 / 20.4 | element 4 |
| 8 | -12.9512 | 0.3427 | air | asphere |
| 9 | 10.7984 | 0.6029 | 1.54 / 56 | element 5, asphere |
| 10 | -1.4275 | 0.1184 | air | asphere |
| 11 | -4.1032 | 0.3964 | 1.53 / 55.7 | element 6, asphere |
| 12 | 1.2652 | 0.2 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.530625 | air |  |
| 15 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1124 | -9.34E-03 | -8.422E-03 | 6.225E-02 | -2.29E-01 | 2.899E-01 | -1.595E-01 | 0 | 0 | 0 |
| 2 | 35.114 | -1.924E-01 | 2.967E-01 | -3.819E-01 | 2.663E-01 | -1.288E-01 | 0 | 0 | 0 | 0 |
| 3 | 32.2921 | -2.839E-01 | 6.151E-01 | -6.667E-01 | 4.13E-01 | -8.878E-02 | 0 | 0 | 0 | 0 |
| 4 | 7.6913 | -1.792E-01 | 3.867E-01 | -3.632E-01 | 9.543E-02 | 5.039E-02 | 0 | 0 | 0 | 0 |
| 5 | 0 | -1.262E-01 | 4.284E-02 | -1.144E+00 | 3.139E+00 | -4.881E+00 | 2.87E+00 | 0 | 0 | 0 |
| 6 | 0 | 5.813E-02 | -2.911E-01 | 5.745E-01 | -2.631E+00 | 5.461E+00 | -5.703E+00 | 2.504E+00 | 0 | 0 |
| 8 | 66.847 | -1.412E-01 | 1.674E-01 | -4.577E-01 | 1.06E+00 | -1.094E+00 | 5.188E-01 | -9.38E-02 | 0 | 0 |
| 9 | 10 | 1.913E-02 | -1.773E-01 | 4.209E-01 | -1.211E+00 | 1.851E+00 | -1.643E+00 | 8.553E-01 | -2.383E-01 | 2.719E-02 |
| 10 | -13.137 | 2.924E-02 | 2.292E-01 | -4.964E-01 | 4.293E-01 | -2.142E-01 | 6.594E-02 | -1.16E-02 | 8.821E-04 | 0 |
| 11 | 1.9437 | -8.438E-02 | 4.123E-02 | -5.22E-03 | 3.195E-03 | -1.812E-03 | 3.818E-04 | -2.775E-05 | 0 | 0 |
| 12 | -10.301 | -1.26E-01 | 7.375E-02 | -3.897E-02 | 1.481E-02 | -3.561E-03 | 4.663E-04 | -2.483E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5301 | mm | 0.0636 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.3598 for the last distance. There the rays do not meet: they come together
  0.5306 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.531 for 1.53 / 55.7,
  1.544 for 1.54 / 56, 1.661 for 1.66 / 20.4 the focal length is 3.525 mm and the rays meet; with
  the printed ones it is 3.591 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
