# Miniature camera lens, 6 elements, 1.46 mm, f/2.4

- lens: US10302917B2/table-1
- source: US10302917B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.46
- f_number: 2.4
- half_field_deg: 71.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ACE SOLUTECH CO., LTD. from the patent "Super wide-angle lens and imaging
device including the same". It has 6 elements and 12 aspheric surfaces. The focal length is 1.46 mm
at f/2.4, with a half field of 71.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.64189 | 0.2 | 1.5441 / 56.09278 | element 1, asphere |
| 2 | 0.61065 | 0.546 | air | asphere |
| 3 | 1.87426 | 0.5611 | 1.5441 / 56.09278 | element 2, asphere |
| 4 | -4.89243 | 0.02 | air | asphere |
| 5 | infinity | 0.04404 | air | stop |
| 6 | -28.90314 | 0.40037 | 1.5441 / 56.09278 | element 3, asphere |
| 7 | -1.20836 | 0.07496 | air | asphere |
| 8 | 8.74404 | 0.2 | 1.65041 / 21.47439 | element 4, asphere |
| 9 | 1.68274 | 0.2196 | air | asphere |
| 10 | -16.69326 | 0.70659 | 1.5441 / 56.09278 | element 5, asphere |
| 11 | -0.7583 | 0.03 | air | asphere |
| 12 | 0.90135 | 0.24 | 1.63916 / 23.5165 | element 6, asphere |
| 13 | 0.52299 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.19733 |  |
| 15 | infinity | 0.71734 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.238E-02 | -1.6012E-01 | 3.034E-02 | 2.03E-02 | -1.082E-02 | 0 |
| 2 | -0.48768 | 1.5481E-01 | 9.4333E-01 | -7.37311E+00 | 2.455379E+01 | -4.490545E+01 | 2.646483E+01 |
| 3 | -11.28293 | 8.343E-02 | -2.0916E-01 | -1.22051E+00 | 2.21642E+00 | -2.90389E+00 | 2.25426E+00 |
| 4 | 0 | -3.6569E-01 | -8.3383E-01 | 9.09693E+00 | -3.108353E+01 | 3.85534E+01 | 0 |
| 6 | 0 | -4.2095E-01 | -2.48131E+00 | 1.609019E+01 | -5.954827E+01 | 0 | 0 |
| 7 | 3.13008 | -6.2064E-01 | 2.38985E+00 | -1.173569E+01 | 3.043838E+01 | -3.558902E+01 | 3.40389E+00 |
| 8 | 0 | -1.31076E+00 | 3.57725E+00 | -1.373857E+01 | 2.543772E+01 | -1.678123E+01 | -1.614668E+01 |
| 9 | -0.18484 | -8.1683E-01 | 2.16519E+00 | -5.16297E+00 | 8.00748E+00 | -7.05515E+00 | 2.58206E+00 |
| 10 | 0 | -2.492E-02 | -4.0123E-01 | 1.45599E+00 | -2.27052E+00 | 1.82566E+00 | -6.2743E-01 |
| 11 | -0.76253 | 4.9069E-01 | -9.3055E-01 | 1.43682E+00 | -1.49741E+00 | 1.00358E+00 | -2.7971E-01 |
| 12 | -7.31604 | -2.2392E-01 | 4.486E-02 | 9.39E-03 | -2.5E-03 | 0 | 0 |
| 13 | -3.92497 | -2.1088E-01 | 1.2101E-01 | -5.773E-02 | 1.777E-02 | -3.12E-03 | 2.4E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.46 | mm | 0.00828 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 0.71734 | mm | 0.029 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The F-number, the field and the focal length were added in the second check from the text of the
  patent.
