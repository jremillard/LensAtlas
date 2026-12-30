# Miniature camera lens, 4 elements

- lens: US11768350B2/table-1
- source: US11768350B2
- example: Table 1, in text.md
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
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 9.703 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5663 behind surface 3, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 2 | infinity | 1.618 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.1326 | air |  |
| 4 | 2.6732 | 1.65 | 1.535 / 56 | element 1, asphere |
| 5 | -9.9574 | 0.0553 | air | asphere |
| 6 | -28.9155 | 0.6289 | 1.615 / 25.9 | element 2, asphere |
| 7 | 1.9134 | 0.3819 | air | asphere |
| 8 | 5.9194 | 0.95 | 1.6714 / 19.2 | element 3, asphere |
| 9 | 8.1097 | 0.15 | air | asphere |
| 10 | 1.9845 | 0.6587 | 1.615 / 25.9 | element 4, asphere |
| 11 | 2.687 | 3.9966 | air | asphere |
| 12 | infinity | 0.2427 | 1.5441 / 56 |  |
| 13 | infinity | 1.0502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.177 | 8.25E-04 | -1.28E-03 | 2.18E-03 | -3.25E-03 | 2.21E-03 | -7.47E-04 | 8.08E-05 |
| 5 | 35.3 | 1.27E-02 | -3.92E-03 | -6.5E-03 | 1.88E-02 | -1.85E-02 | 1.27E-02 | -6.17E-03 |
| 6 | 50.6 | -3.85E-02 | 2.52E-02 | -3.05E-03 | 3.11E-04 | 6.92E-04 | -3.71E-04 | -1.8E-04 |
| 7 | 0.295 | -7.33E-02 | 4.57E-02 | -1.21E-02 | 7.2E-03 | -2.18E-03 | 2.82E-03 | -6.57E-03 |
| 8 | 19.5 | 3.11E-02 | -2.67E-02 | 2.69E-02 | -1.51E-02 | 1.85E-03 | 0 | 0 |
| 9 | 31.3 | 1.91E-02 | -4.47E-03 | -6.41E-03 | 1.83E-02 | -9.51E-03 | -8.56E-03 | 6.59E-03 |
| 10 | -1.91 | -2.3E-02 | 5.09E-03 | -8.91E-04 | 4.56E-03 | -5.12E-03 | 1.76E-03 | 3.33E-04 |
| 11 | 1.97 | -4.77E-02 | -6E-03 | 1.32E-02 | -2.11E-02 | 1.58E-02 | -4.42E-03 | 2.49E-12 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 1.58E-05 | -3.64E-06 |
| 5 | 1.62E-03 | -1.64E-04 |
| 6 | -4.14E-05 | 4.13E-05 |
| 7 | 2.79E-03 | 9.37E-14 |
| 8 | 0 | 0 |
| 9 | 2.47E-15 | 1.22E-15 |
| 10 | 0 | 0 |
| 11 | -2.12E-15 | 1.89E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.0502 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 9.703 mm follows from the table.
