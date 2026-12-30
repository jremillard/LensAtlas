# Miniature camera lens, 3 elements, 3.88 mm

- lens: US7236314B2/embodiment-1
- source: US7236314B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Asia Optical Co., Inc. from the patent "Compact lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 3.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.35 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.254371 | 1 | 1.5435 / 56.8 | element 1, asphere |
| 2 | 2.891737 | 0.7 | air | asphere |
| 3 | -0.8398514 | 0.6 | 1.5854 / 30 | element 2, asphere |
| 4 | -1.422601 | 0.1 | air | asphere |
| 5 | 4.534197 | 1.65 | 1.816 / 46.6 | element 3 |
| 6 | -67.19731 | 1.107396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 5.7412443E-02 | 9.0357481E-02 | -1.6258233E-01 | 1.8935324E-01 | -7.0949038E-02 |
| 2 | -25.70336 | 1.1765694E-01 | 7.1733489E-01 | -8.6683466E+00 | 3.5231229E+01 | -5.1309397E+01 |
| 3 | 0.4515092 | 1.8596367E-02 | -7.0811228E-03 | 1.8135152E+00 | -3.0730054E+00 | 0 |
| 4 | -0.531608 | -4.4394887E-03 | -5.2206289E-02 | 1.3607374E-01 | -1.0480404E-01 | 1.4336758E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
