# Miniature camera lens, 6 elements, f/1.9

- lens: US9207431B2/embodiment-2
- source: US9207431B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.9
- half_field_deg: 33.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system and
electronic apparatus employing the same". It has 6 elements and 9 aspheric surfaces. The patent prints no focal length; the table gives 6.818 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 3.592.
- Half field: 33.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.039 | 1.3 | 1.544 / 56.09 | element 1, asphere |
| 2 | 94.747 | 0.205 | air | stop, asphere |
| 3 | 5.238 | 0.5 | 1.643 / 22.4 | element 2, asphere |
| 4 | 2.738 | 0.552 | air | asphere |
| 5 | 27.918 | 0.8 | 1.544 / 56.09 | element 3, asphere |
| 6 | -7.084 | 0.05 | air | asphere |
| 7 | -5.99 | 0.6 | 1.636 / 23.9 | element 4 |
| 8 | -8.778 | 0.267 | air |  |
| 9 | -6.229 | 1.8 | 1.544 / 56.09 | element 5 |
| 10 | -1.872 | 0.146 | air | asphere |
| 11 | -102.399 | 1.156 | 1.544 / 56.09 | element 6, asphere |
| 12 | 1.864 | 1 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.177 | 1.08E-03 | -5.54E-04 | 3.99E-04 | -6.19E-05 | 0 | 0 |
| 2 | 99 | -5.51E-03 | 4.94E-03 | -9.6E-04 | -1.82E-04 | 4.34E-05 | 0 |
| 3 | -13.3 | -2.46E-02 | 1.31E-02 | -4.4E-03 | 3.06E-04 | 4.22E-05 | 0 |
| 4 | 0 | -3.72E-02 | 1.53E-02 | -4.96E-03 | 6.25E-04 | 0 | 0 |
| 5 | -94.7 | -1.08E-02 | 5.85E-04 | 7.72E-04 | -2.86E-04 | 0 | 0 |
| 6 | 1.7 | -8.11E-03 | 2.41E-03 | -5.71E-04 | 4.64E-05 | 0 | 0 |
| 10 | -4.32 | -1.32E-02 | 2.72E-03 | -4.45E-04 | 5.99E-05 | -2.79E-06 | 0 |
| 11 | -45.5 | -1.62E-02 | 1.2E-03 | 3.57E-05 | -3.7E-06 | -3.96E-08 | 4.75E-09 |
| 12 | -6.23 | -9.96E-03 | 1.05E-03 | -9.84E-05 | 6.1E-06 | -2.37E-07 | 4.37E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.361 | mm | 0.14 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 6.818 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 1.898.
- The half field is from Table 13 of the patent, which lists all five embodiments.
