# Miniature camera lens, 6 elements, -3.80928 mm

- lens: US11726301B2/table-13
- source: US11726301B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -3.80928
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and
electronic device including the same". It has 6 elements and 12 aspheric surfaces. The focal length
is -3.80928 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.336561 | 0.544296 | 1.5441 / 56.09 | element 1, asphere |
| 2 | 7.603372 | 0.120526 | air | asphere |
| 3 | -485.973 | 0.313817 | 1.6737 / 19.25 | element 2, asphere |
| 4 | 5.502457 | 0.361361 | air | asphere |
| 5 | 19.58728 | 0.22 | 1.59294 / 31.10 | element 3, asphere |
| 6 | 19.05897 | 0.146213 | air | asphere |
| 7 | 7.714621 | 0.22 | 1.66917 / 19.70 | element 4, asphere |
| 8 | 6.033614 | 0.32176 | air | asphere |
| 9 | 16.48896 | 0.314722 | 1.59572 / 28.70 | element 5, asphere |
| 10 | -3.65652 | 0.510038 | air | asphere |
| 11 | 19.39117 | 0.337765 | 1.57913 / 33.90 | element 6, asphere |
| 12 | 1.38632 | 0.163917 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.20 | filter or cover glass |
| 14 | infinity | 0.461456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.275786 | -3.012E-02 | -5.064E-02 | 1.00984E-01 | -5.46804E+00 | 9.383538E+00 | -9.04894E+00 | 3.572005E+00 |
| 2 | -128.797 | -7.671E-02 | 9.5016E-02 | -1.64779E+00 | 1.086562E+02 | -1.5636E+02 | 1.227601E+02 | -4.04083E+01 |
| 3 | 308411.9 | -5.93E-02 | 2.01743E-01 | -7.7579E-01 | 6.025096E+01 | -9.04071E+01 | 7.463873E+01 | -2.60263E+01 |
| 4 | 16.10365 | 2.7754E-02 | 2.30328E-01 | -1.15763E+00 | 1.75841E+02 | -3.1277E+02 | 3.021114E+02 | -1.21939E+02 |
| 5 | 0 | -1.4943E-01 | 3.29266E-01 | -3.22588E+00 | 1.089093E+02 | -1.40519E+02 | 1.012685E+02 | -3.06638E+01 |
| 6 | -223.237 | -2.1448E-01 | 5.47116E-01 | -3.00292E+00 | 3.136806E+01 | -2.77478E+01 | 1.302908E+01 | -2.20486E+00 |
| 7 | -16.9935 | -3.6296E-01 | 5.23631E-01 | -1.06775E+00 | 9.962776E+00 | -1.163E+01 | 7.579889E+00 | -2.05963E+00 |
| 8 | 0 | -3.3197E-01 | 1.9182E-01 | 2.12233E-01 | -2.43684E+00 | 1.615869E+00 | -5.9089E-01 | 8.9055E-02 |
| 9 | 0 | 2.5831E-02 | -4.4791E-01 | 1.194608E+00 | -2.32788E+00 | 1.211492E+00 | -3.4583E-01 | 4.0595E-02 |
| 10 | -1.44658 | 9.1009E-02 | -2.5576E-01 | 5.80848E-01 | -2.3928E-01 | 5.7145E-02 | -7.25E-03 | 3.78E-04 |
| 11 | -12.6817 | -6.0506E-01 | 6.39085E-01 | -3.9897E-01 | 8.203E-03 | -9.4E-04 | 6.23E-05 | -1.81E-06 |
| 12 | -11.6076 | -2.7909E-01 | 2.54791E-01 | -1.5675E-01 | 3.458E-03 | -4.3E-04 | 3.15E-05 | -1.03E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -3.80928 | mm | 8 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
