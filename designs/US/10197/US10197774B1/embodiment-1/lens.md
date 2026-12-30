# Miniature camera lens, 6 elements, 4.569 mm, f/2.2

- lens: US10197774B1/embodiment-1
- source: US10197774B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.569
- f_number: 2.2
- half_field_deg: 40.365
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.569 mm at f/2.2, with a half field of
40.365 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.2 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.365 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.713 | 0.591 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 7.372 | 0.067 | air | asphere |
| 3 | 6.793 | 0.328 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.234 | 0.45 | air | asphere |
| 5 | -150.025 | 0.513 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -6.838 | 0.272 | air | asphere |
| 7 | -5.327 | 0.355 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -9.325 | 0.379 | air | asphere |
| 9 | 2.866 | 0.442 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -46.533 | 0.828 | air | asphere |
| 11 | -1.39 | 0.276 | 1.713 / 53.87 | element 6, asphere |
| 12 | -5.898 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.28592 | 5.1883E-03 | 8.4534E-04 | -1.0723E-02 | 5.2957E-03 | -1.0306E-02 | 3.3319E-03 | -4.9415E-03 |
| 2 | 10.672 | -1.3809E-01 | 1.02E-01 | -3.2722E-02 | -3.4945E-02 | 8.0205E-03 | 6.7722E-03 | -2.6136E-03 |
| 3 | 23.716 | -1.5844E-01 | 1.7071E-01 | -5.982E-02 | -2.3704E-02 | 9.5151E-03 | 1.3357E-02 | -3.3064E-03 |
| 4 | 5.4172 | -4.6361E-02 | 8.0437E-02 | -2.5747E-02 | 1.5441E-02 | -3.3768E-02 | 4.4662E-02 | -1.678E-02 |
| 5 | 0 | -7.4401E-02 | -1.4146E-02 | -1.3275E-02 | -1.8401E-02 | 2.4606E-02 | -2.5697E-02 | 1.5551E-02 |
| 6 | -6.3599 | -7.0277E-02 | -1.9604E-02 | 3.4523E-03 | 2.5951E-03 | -1.3926E-02 | 9.4235E-03 | -9.6196E-04 |
| 7 | -54.237 | -1.2076E-01 | 7.1851E-02 | -1.4057E-02 | -2.0996E-04 | 2.4784E-03 | -1.2793E-03 | 1.6633E-04 |
| 8 | 1.0226 | -1.2253E-01 | 6.0471E-02 | -7.7593E-04 | -2.0674E-03 | -3.181E-04 | 1.1129E-04 | -3.0809E-06 |
| 9 | -2.1848 | -6.371E-02 | 1.7843E-03 | -4.8502E-04 | -9.6903E-04 | 5.9277E-04 | -1.8946E-04 | 2.308E-05 |
| 10 | 0 | 3.2513E-02 | -3.2153E-02 | 9.0373E-03 | -1.5364E-03 | 1.8029E-04 | -1.566E-05 | 8.5424E-07 |
| 11 | -1.7421 | 2.2194E-02 | -1.5711E-02 | 5.8145E-03 | -9.9072E-04 | 8.9603E-05 | -4.2322E-06 | 8.471E-08 |
| 12 | -23.14 | 4.4143E-03 | -8.3799E-03 | 2.6468E-03 | -5.116E-04 | 5.2776E-05 | -2.6506E-06 | 5.9948E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.569 | mm | 0.0183 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
