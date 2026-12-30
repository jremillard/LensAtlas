# Miniature camera lens, 4 elements

- lens: US11768350B2/table-11
- source: US11768350B2
- example: Table 11, in text.md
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
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 9.66 mm.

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
| 4 | 2.4809 | 1.241 | 1.535 / 56 | element 1, asphere |
| 5 | -10.005 | 0.2107 | air | asphere |
| 6 | -5.9163 | 0.6414 | 1.615 / 25.9 | element 2, asphere |
| 7 | 2.6451 | 0.3611 | air | asphere |
| 8 | 32.2309 | 0.772 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -17.3757 | 0.0618 | air | asphere |
| 10 | 2.1068 | 0.5981 | 1.615 / 25.9 | element 4, asphere |
| 11 | 2.3614 | 4.31 | air | asphere |
| 12 | infinity | 0.21 | 1.5441 / 56 |  |
| 13 | infinity | 1.1618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 1.15E-03 | -1.43E-04 | 1.36E-03 | -1.6E-03 | 9.08E-04 | -2.46E-04 | 2.6E-05 |
| 5 | 0 | 1.8E-02 | -3.31E-03 | 8.52E-04 | 6.83E-04 | -5.05E-06 | -3.03E-04 | 8.39E-05 |
| 6 | 0 | -1.14E-02 | 1.75E-02 | -3.01E-03 | -8.68E-04 | 1.87E-04 | -3.58E-06 | 1.61E-05 |
| 7 | 0 | -6.4E-02 | 3.66E-02 | -8.99E-03 | -1.67E-03 | -1.71E-03 | 1.55E-03 | -3.18E-04 |
| 8 | 0 | 2.64E-02 | -2.66E-02 | 7.11E-03 | -3.65E-03 | 2.89E-04 | 0 | 0 |
| 9 | 0 | -2.06E-02 | -6.54E-03 | -8.22E-03 | 8.05E-03 | -2E-03 | 0 | 0 |
| 10 | 0 | -1.25E-01 | -1.1E-02 | -6.19E-03 | 1.41E-02 | -4.63E-03 | 0 | 0 |
| 11 | 0 | -6.87E-02 | -3.26E-02 | 3.18E-02 | -1.13E-02 | 1.41E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.1618 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 9.66 mm follows from the table.
