# Miniature camera lens, 5 elements, 3.73 mm, f/2.45

- lens: US11966028B2/table-1
- source: US11966028B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD from the patent "Optical lens, camera
module and front camera". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm at
f/2.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.610065 | 0.86016 | 1.54 / 55.9 | element 1, asphere |
| 2 | 8.377256 | 0.030181 | air | asphere |
| 3 | 10.27445 | 0.216748 | 1.67 / 19.2 | element 2, asphere |
| 4 | 3.926787 | 0.256596 | air | asphere |
| 5 | 3.699464 | 0.317756 | 1.64 / 23.5 | element 3, asphere |
| 6 | 4.177242 | 0.380121 | air | asphere |
| 7 | -7.83723 | 0.752174 | 1.54 / 55.9 | element 4, asphere |
| 8 | -1.25456 | 0.505479 | air | asphere |
| 9 | -1.35843 | 0.370323 | 1.53 / 55.6 | element 5, asphere |
| 10 | 5.572868 | 0.3 | air | asphere |
| 11 | infinity | 0.21 | 1.51 | cover glass |
| 12 | infinity | 0.295438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.39206 | -2.109E-02 | 1.36323E-01 | -3.7381E-01 | 2.36975E-01 | 1.496053E+00 | -5.75625E+00 | 9.948582E+00 |
| 2 | -81.0571 | -1.4217E-01 | 1.49877E-01 | 3.3171E-02 | -9.1181E-01 | -8.491E-02 | 4.208622E+00 | 2.144105E+00 |
| 3 | 0 | -1.359E-01 | 4.81958E-01 | -1.04684E+00 | 4.10585E-01 | 1.376978E+00 | 6.6312E-01 | -2.21877E+00 |
| 4 | 6.204578 | -2.73E-02 | 2.0896E-01 | -4.1393E-01 | 7.09261E-01 | -1.25275E+00 | 2.33429E-01 | 5.370508E+00 |
| 5 | 0.690906 | -1.7739E-01 | 8.0799E-02 | 2.349E-01 | -1.40717E+00 | 2.853683E+00 | -1.88136E+00 | -2.19131E+00 |
| 6 | 0 | -1.6342E-01 | 1.33151E-01 | -1.8726E-01 | 1.456E-01 | -6.085E-02 | 9.6963E-02 | -1.5236E-01 |
| 7 | -6.35652 | -1.1724E-01 | 1.00143E-01 | -7.307E-02 | 7.872E-03 | -9.65E-03 | 1.347E-02 | 8.068E-03 |
| 8 | -0.55694 | 5.5402E-02 | 3.0638E-02 | 2.734E-03 | -1.67E-03 | 2.43E-05 | -4E-04 | -6.1E-05 |
| 9 | -0.74975 | 8.6011E-02 | -5.66E-03 | 2.09E-04 | 6.94E-05 | -8.5E-06 | -9.3E-07 | 4.59E-07 |
| 10 | 2.47542 | -5.458E-02 | 1.3861E-02 | -3.28E-03 | 3.57E-04 | -4.9E-06 | -2.5E-06 | -3.1E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -8.64525E+00 | 3.023064E+00 |
| 2 | -1.31916E+01 | 8.541888E+00 |
| 3 | 2.0723E-02 | 7.68906E-01 |
| 4 | -9.89845E+00 | 5.707015E+00 |
| 5 | 4.210459E+00 | -1.95797E+00 |
| 6 | 1.00958E-01 | -2.411E-02 |
| 7 | -8.8E-03 | 1.694E-03 |
| 8 | 1.25E-04 | -2.1E-05 |
| 9 | -4.5E-08 | 1.76E-09 |
| 10 | 1.43E-07 | -1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.338933 | mm | 0.057 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
