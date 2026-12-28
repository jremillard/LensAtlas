# Miniature camera lens, 6 elements, 4.566 mm, f/1.6

- lens: US9482847B1/embodiment-4
- source: US9482847B1
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.566
- f_number: 1.6
- half_field_deg: 40.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.566 mm at
f/1.6, with a half field of 40.01 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.008 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | -0.279 | air | stop |
| 3 | 2.698081453 | 0.616 | 1.565 / 58 | element 1, asphere |
| 4 | 36.82124997 | 0.375 | air | asphere |
| 5 | -5.599970494 | 0.23 | 1.607 / 26.6 | element 2, asphere |
| 6 | -149.7883556 | 0.368 | air | asphere |
| 7 | 5.752465942 | 0.464 | 1.65 / 21.4 | element 3, asphere |
| 8 | 6.387741751 | 0.139 | air | asphere |
| 9 | -23.32994927 | 0.976 | 1.565 / 58 | element 4, asphere |
| 10 | -11.52618887 | 0.314 | air | asphere |
| 11 | 49.71647639 | 1.252 | 1.565 / 58 | element 5, asphere |
| 12 | -1.688505823 | 0.625 | air | asphere |
| 13 | -9.822830406 | 0.422 | 1.583 / 30.2 | element 6, asphere |
| 14 | 1.808263704 | 0.5 | air | asphere |
| 15 | infinity | 0.2 | 1.517 / 64.13 |  |
| 16 | infinity | 0.401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.2680001 | 1.316584E-03 | 1.654305E-03 | -4.406612E-04 | 2.852399E-04 | 0 | 0 |
| 4 | -18.48417 | 5.502135E-03 | 1.030648E-03 | -7.0048E-04 | 2.565656E-04 | 0 | 0 |
| 5 | -20.8966 | 2.826502E-02 | -7.995208E-03 | -5.262944E-04 | 7.33741E-04 | 0 | 0 |
| 6 | -50 | 2.22572E-02 | -7.843901E-03 | -2.150821E-04 | 1.11202E-04 | 0 | 0 |
| 7 | -0.2534165 | -5.675412E-02 | -5.032857E-03 | -2.681002E-03 | -1.30029E-03 | 0 | 0 |
| 8 | -6.878887 | -1.78272E-02 | -5.140508E-03 | -3.918157E-05 | 3.014709E-04 | 0 | 0 |
| 9 | 50 | 1.397688E-03 | -1.205056E-03 | 3.299426E-04 | 5.151536E-05 | 0 | 0 |
| 10 | 21.69366 | -2.694632E-02 | -4.86246E-03 | -1.368707E-04 | 3.369471E-04 | 0 | 0 |
| 11 | 17.78288 | -3.45446E-02 | 4.257124E-03 | -4.341389E-03 | -1.393984E-04 | 3.646512E-04 | -3.978753E-05 |
| 12 | -2.821013 | -6.866895E-03 | -3.119914E-03 | -9.804925E-05 | -2.160941E-05 | 1.529787E-06 | 2.078856E-06 |
| 13 | 3.538467 | -3.588595E-02 | 4.630364E-03 | -5.355993E-05 | -5.729928E-05 | 3.892946E-06 | -1.722633E-07 |
| 14 | -5.692642 | -2.557653E-02 | 4.670552E-03 | -4.786285E-04 | 1.246726E-05 | 7.337188E-07 | -3.843737E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.566 | mm | 0.0183 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.103 | mm | 0.0408 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.525 | mm | 0.0762 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 68.468 | mm | 0.548 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.027 | mm | 0.312 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.907 | mm | 0.0233 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.571 | mm | 0.0206 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.008 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element3` (calculated 69.1036): weak high-dispersion element; printed focal
  lengths are at 555 nm, indices are d-line (68.468 vs 69.10).
