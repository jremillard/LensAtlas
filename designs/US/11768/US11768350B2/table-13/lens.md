# Miniature camera lens, 4 elements

- lens: US11768350B2/table-13
- source: US11768350B2
- example: Table 13, in text.md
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

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 9.507 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5597 behind surface 3, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.544 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.544 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1194 | air |  |
| 4 | 3 | 1.4 | 1.535 / 56 | element 1, asphere |
| 5 | -8.8982 | 0.1481 | air | asphere |
| 6 | -250 | 0.6926 | 1.615 / 25.9 | element 2, asphere |
| 7 | 2.6655 | 0.3965 | air | asphere |
| 8 | -6.9257 | 0.9734 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -9.1355 | 0.04 | air | asphere |
| 10 | 2.1 | 0.7968 | 1.615 / 25.9 | element 4, asphere |
| 11 | 2.4196 | 4.0062 | air | asphere |
| 12 | infinity | 0.21 | 1.5441 / 56 |  |
| 13 | infinity | 1.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.18 | 1.33E-03 | -1.2E-03 | 1.44E-03 | -1.72E-03 | 9.06E-04 | -2.35E-04 | 2.32E-05 |
| 5 | 25.1 | 1.82E-02 | -5.52E-03 | 7.08E-04 | 5.84E-04 | 7.92E-05 | -2.36E-04 | 6.13E-05 |
| 6 | 99 | -3.21E-02 | 1.43E-02 | -1.97E-03 | -4.48E-04 | 1.23E-04 | -5.25E-05 | 3.04E-05 |
| 7 | -0.391 | -6.6E-02 | 3.87E-02 | -1.2E-02 | -5.44E-04 | -2.21E-03 | 1.26E-03 | 0 |
| 8 | -52.1 | 4.71E-02 | -2.66E-02 | 1.38E-02 | -7.76E-03 | -4.38E-04 | 8.55E-04 | 1.1E-05 |
| 9 | -72.8 | -1.08E-02 | -2.08E-03 | -5.87E-03 | 6.23E-03 | -2.48E-03 | 7.56E-05 | 9.39E-05 |
| 10 | 0.426 | -1.12E-01 | -3.72E-03 | -6.78E-03 | 8.26E-03 | -3.12E-03 | 2.47E-05 | 5.47E-13 |
| 11 | 0.509 | -6.67E-02 | -1.63E-02 | 1.55E-02 | -5.31E-03 | 1.72E-04 | 1.52E-04 | 6.41E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.16 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 9.507 mm follows from the table.
