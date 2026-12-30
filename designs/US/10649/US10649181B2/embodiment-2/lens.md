# Miniature camera lens, 6 elements, 4.164 mm, f/2

- lens: US10649181B2/embodiment-2
- source: US10649181B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.164
- f_number: 2
- half_field_deg: 40.145
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.164 mm at f/2, with a half field of
40.145 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.286 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.145 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.859 | 0.395 | 1.6553 / 56.3 | element 1, asphere |
| 2 | 2.249 | 0.144 | air | asphere |
| 3 | 2.554 | 0.459 | 1.514 / 56.8 | element 2, asphere |
| 4 | 6.035 | 0.251 | air | asphere |
| 5 | 16.839 | 0.294 | 1.6022 / 23.94 | element 3, asphere |
| 6 | 16.729 | 0.226 | air | asphere |
| 7 | -3.284 | 0.55 | 1.7057 / 57.77 | element 4, asphere |
| 8 | -1.718 | 0.079 | air | asphere |
| 9 | -1.486 | 0.293 | 1.6506 / 25.6 | element 5, asphere |
| 10 | -3.68 | 0.295 | air | asphere |
| 11 | 1.623 | 0.797 | 1.71 / 37.95 | element 6, asphere |
| 12 | 1.610572 | 0.765 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.748 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.45313 | -1.3293108E-02 | 4.710955E-03 | -1.3387598E-02 | 1.364468E-02 | -9.430183E-03 | 3.15505E-03 | -8.99612E-04 |
| 2 | 0.11789 | -2.6355114E-02 | -4.587888E-03 | 1.007746E-03 | -3.299726E-03 | -8.053195E-03 | 7.757445E-03 | -4.504099E-03 |
| 3 | -9.229 | 2.3458932E-02 | -4.5142797E-02 | -3.543865E-03 | 3.5360151E-02 | -6.4096254E-02 | 3.0746891E-02 | -5.801525E-03 |
| 4 | 20.531 | -5.1287129E-02 | -5.3741852E-02 | -2.5668409E-02 | 5.7579222E-02 | -7.6973153E-02 | 3.3022058E-02 | -1.231274E-03 |
| 5 | 0 | -8.6392143E-02 | -4.2230277E-02 | -5.2605162E-02 | -4.412841E-03 | 2.7065103E-02 | 3.564449E-03 | -2.235752E-03 |
| 6 | 0 | -5.9915065E-02 | 8.3687186E-02 | -2.1223282E-01 | 2.2510687E-01 | -1.1838921E-01 | 2.4482585E-02 | 1.075558E-03 |
| 7 | 4.7877 | -2.8201762E-02 | 3.5460897E-02 | 6.702367E-02 | -5.7178361E-02 | -1.148695E-02 | 2.1843341E-02 | -4.269337E-03 |
| 8 | -0.40058 | 1.6425957E-02 | -7.0277388E-02 | 9.1581808E-02 | -4.76889E-02 | 8.557139E-03 | 5.73269E-04 | 3.82769E-04 |
| 9 | -5.7257 | 1.37565E-02 | -1.875459E-01 | 3.6383212E-01 | -4.3640489E-01 | 3.0353108E-01 | -1.1027941E-01 | 1.6113198E-02 |
| 10 | -3.8603 | -1.3969898E-01 | 2.3870986E-01 | -2.5786338E-01 | 1.7254374E-01 | -6.4684854E-02 | 1.25E-02 | -9.81E-04 |
| 11 | -8.571 | -1.3969898E-01 | 2.3509451E-02 | -1.292343E-03 | -2.67502E-04 | 1.25E-05 | 6.82E-06 | -7.01E-07 |
| 12 | -5.3574 | -9.4200298E-02 | 1.6896523E-02 | -2.959814E-03 | 3.11208E-04 | -1.74E-05 | 4.46E-07 | -1.14E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.164 | mm | 0.0167 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
- Unclear: the patent prints the same A4 for surfaces 10 and 11, to the last digit, in every
  embodiment of this family. One of them must be a copying fault, most likely the one of surface 11,
  and the true value is lost. The table is kept as printed; light from the edge of the field is not
  focused sharply.
