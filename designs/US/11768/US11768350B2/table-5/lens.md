# Miniature camera lens, 4 elements

- lens: US11768350B2/table-5
- source: US11768350B2
- example: Table 5, in text.md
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
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 9.705 mm.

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
| 4 | 2.509 | 1.6106 | 1.535 / 56 | element 1, asphere |
| 5 | -9.5162 | 0.058 | air | asphere |
| 6 | -76.5761 | 0.6294 | 1.615 / 25.9 | element 2, asphere |
| 7 | 1.9524 | 0.4619 | air | asphere |
| 8 | 13.3463 | 0.95 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -9.8419 | 0.1038 | air | asphere |
| 10 | 5.3395 | 0.95 | 1.615 / 25.9 | element 4, asphere |
| 11 | 3.7017 | 3.4487 | air | asphere |
| 12 | infinity | 0.2427 | 1.5441 / 56 |  |
| 13 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.107 | 1.54E-03 | -8.33E-04 | 2.21E-03 | -3.24E-03 | 2.22E-03 | -7.45E-04 | 8.06E-05 |
| 5 | 31 | 1.42E-02 | -3.04E-03 | -7.01E-03 | 1.87E-02 | -1.85E-02 | 1.28E-02 | -6.17E-03 |
| 6 | 99 | -4.37E-02 | 2.44E-02 | -2.28E-03 | 2.48E-04 | 4.71E-04 | -4.27E-04 | -1.42E-04 |
| 7 | 0.0935 | -8.61E-02 | 5.72E-02 | -7.78E-03 | 5.85E-03 | -1.38E-03 | 2.82E-03 | -6.57E-03 |
| 8 | 76.2 | 7.89E-05 | -2.08E-03 | 2.72E-02 | -1.67E-02 | 4.39E-03 | 0 | 0 |
| 9 | 3.19 | 2.07E-02 | -4.2E-03 | -4.99E-03 | 2.26E-02 | -9.48E-03 | -8.56E-03 | 6.59E-03 |
| 10 | 1.09 | -1.66E-02 | -9.6E-03 | 4.46E-03 | 6.16E-03 | -5.13E-03 | 1.76E-03 | 3.33E-04 |
| 11 | 2.43 | -3.46E-02 | -5.09E-03 | 1.43E-02 | -2.07E-02 | 1.58E-02 | -4.42E-03 | 2.48E-12 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 1.55E-05 | -3.59E-06 |
| 5 | 1.61E-03 | -1.64E-04 |
| 6 | -2.62E-05 | 3.81E-05 |
| 7 | 2.79E-03 | 9.36E-14 |
| 8 | 0 | 0 |
| 9 | 2.03E-15 | 1.11E-15 |
| 10 | 0 | 0 |
| 11 | -2.91E-15 | 1.77E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.07 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 9.705 mm follows from the table.
