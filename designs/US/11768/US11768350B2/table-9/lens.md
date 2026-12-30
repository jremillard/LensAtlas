# Miniature camera lens, 4 elements

- lens: US11768350B2/table-9
- source: US11768350B2
- example: Table 9, in text.md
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
system and portable electronic device". It has 4 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 9.715 mm.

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
| 4 | 2.5079 | 1.5845 | 1.535 / 56 | element 1, asphere |
| 5 | -9.1988 | 0.0461 | air | asphere |
| 6 | -118.74 | 0.62 | 1.615 / 25.9 | element 2, asphere |
| 7 | 2.744 | 0.5769 | air | asphere |
| 8 | -7.5014 | 0.95 | 1.6714 / 19.2 | element 3, asphere |
| 9 | -2.9061 | 0.1276 | air | asphere |
| 10 | -9.9496 | 0.95 | 1.615 / 25.9 | element 4, asphere |
| 11 | 6.1682 | 3.3503 | air | asphere |
| 12 | infinity | 0.2427 | 1.5441 / 56 |  |
| 13 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.0701 | 2.41E-03 | -7.18E-04 | 2.15E-03 | -3.24E-03 | 2.22E-03 | -7.45E-04 | 8.04E-05 |
| 5 | 31.7 | 1.45E-02 | -2.67E-03 | -7.14E-03 | 1.87E-02 | -1.85E-02 | 1.28E-02 | -6.16E-03 |
| 6 | -99 | -4.43E-02 | 2.39E-02 | -2E-03 | 3.62E-04 | 4.64E-04 | -4.46E-04 | -1.5E-04 |
| 7 | 0.241 | -8.39E-02 | 5.98E-02 | -1.09E-02 | 5.46E-03 | 1.12E-03 | 2.82E-03 | -6.57E-03 |
| 8 | 15.8 | -7.91E-03 | 9.71E-03 | 2.76E-02 | -1.94E-02 | 6.66E-03 | 0 | 0 |
| 9 | 1.29 | 2.84E-02 | -7.15E-03 | -3.68E-03 | 2.27E-02 | -9.48E-03 | -8.56E-03 | 6.59E-03 |
| 10 | 28 | -2.69E-02 | -1.59E-02 | 1.99E-03 | 8.55E-03 | -5.13E-03 | 1.76E-03 | 3.33E-04 |
| 11 | 0.0909 | -4.16E-02 | 9.08E-04 | 1.32E-02 | -2.08E-02 | 1.58E-02 | -4.42E-03 | 2.48E-12 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 1.54E-05 | -3.6E-06 |
| 5 | 1.62E-03 | -1.63E-04 |
| 6 | -2.55E-05 | 4.07E-05 |
| 7 | 2.79E-03 | 9.36E-14 |
| 8 | 0 | 0 |
| 9 | 1.81E-15 | 1.09E-15 |
| 10 | 0 | 0 |
| 11 | -2.93E-15 | 1.76E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.05 | mm | 0.19 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 9.715 mm follows from the table.
