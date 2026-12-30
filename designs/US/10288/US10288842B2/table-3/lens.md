# Miniature camera lens, 4 elements

- lens: US10288842B2/table-3
- source: US10288842B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY ENTERPRISE CO., LTD. from the patent "Optical lens". It has 4
elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 5.245 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.96 | 0.839 | 1.54 / 56 | element 1, asphere |
| 2 | 9.385 | 0 | air | asphere |
| 3 | infinity | 0.099 | air | stop |
| 4 | -6.697 | 0.25 | 1.64 / 24 | element 2, asphere |
| 5 | -101.22 | 1.292 | air | asphere |
| 6 | -9.477 | 0.943 | 1.54 / 56 | element 3, asphere |
| 7 | -2.286 | 1.319 | air | asphere |
| 8 | -2.902 | 0.312 | 1.54 / 56 | element 4, asphere |
| 9 | 6.532 | 0.184 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 11 | infinity | 0.57 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.163 | -6.37E-04 | 1.81E-02 | -8.84E-03 | -1.72E-02 | 2.29E-02 | -7.49E-03 | 0 |
| 2 | 0 | -3.88E-02 | 5.26E-02 | -5.1E-02 | -6.5E-02 | 1.5E-01 | -7.88E-02 | 0 |
| 4 | 0 | 3.97E-02 | 7.28E-03 | -1.02E-02 | 1.22E-03 | -6.28E-03 | 5.21E-04 | 0 |
| 5 | 0 | 8.33E-02 | 2.05E-02 | -2.66E-02 | 3.81E-02 | -3.97E-02 | 1.63E-02 | 0 |
| 6 | 12.6 | -1.2E-02 | -1.13E-03 | -2.68E-03 | 1.89E-03 | -1.21E-03 | 4.17E-04 | -5.98E-05 |
| 7 | -2.72 | -2.4E-02 | -1.17E-03 | -1.16E-03 | 9.81E-04 | -4.42E-04 | 7.66E-05 | -4.04E-06 |
| 8 | -0.883 | -4.52E-02 | -1.8E-03 | 5.79E-03 | -1.82E-03 | 2.85E-04 | -2.25E-05 | 7.02E-07 |
| 9 | 0.204 | -4.24E-02 | 6.4E-03 | -6.65E-04 | 4.06E-05 | -1.54E-06 | 7.04E-09 | 1.78E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.57 | mm | 0.1 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.245 mm follows from the table.
- The stop was added in the second check from the text of the patent. The table marks surface 3 as
  the stop (St).
