# Miniature camera lens, 4 elements, 1 mm, f/1.7

- lens: US8830591B2/example-4
- source: US8830591B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Projection lens and projection
display apparatus". It has 4 elements and 7 aspheric surfaces. The focal length is 1 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 111.969 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.0016 | 0.1009 | 1.58501 / 61.7 | element 1, asphere |
| 2 | 0.5787 | 0.2779 | air | asphere |
| 3 | 1.9382 | 0.4956 | 1.57421 / 41.1 | element 2, asphere |
| 4 | -1.0781 | 0.7728 | air | asphere |
| 5 | -3.1975 | 0.4024 | 1.58104 / 61.9 | element 3, asphere |
| 6 | -0.8773 | 1.614 | air | asphere |
| 7 | 1.4241 | 0.4035 | 1.53114 / 55.4 | element 4, asphere |
| 8 | infinity | 0.0403 | air |  |
| 9 | infinity | 0.1412 | 1.52308 / 58.6 |  |
| 10 | infinity | 0.019248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.949565 | 1.4139E-01 | -2.72E-02 | -1.1274E-01 | -1.0553E-01 | -1.9233E-02 | 1.0842E-01 | 2.3831E-01 |
| 2 | -0.9967846 | 7.8592E-02 | 1.3589E-02 | -1.3719E-02 | -1.8213E-02 | -4.499E-02 | -1.0215E-01 | -1.8928E-01 |
| 3 | -0.910052 | 2.1576E-02 | -1.0805E-01 | 1.6563E-02 | 3.512E-01 | 7.2079E-01 | 8.7087E-01 | 5.4015E-01 |
| 4 | -0.952234 | 4.5737E-02 | -2.3734E-02 | -8.5447E-03 | 3.3409E-01 | 6.4388E-01 | 4.6059E-01 | -2.8213E-02 |
| 5 | -115.23 | -5.0928E-02 | 8.2093E-02 | 1.9139E-01 | 2.8028E-01 | 3.3835E-01 | 3.492E-01 | 2.4232E-01 |
| 6 | -1.03983 | 6.7605E-03 | 7.6635E-02 | 1.4281E-01 | 1.9503E-01 | 1.9507E-01 | 1.6863E-01 | 1.0126E-01 |
| 7 | -0.948456 | 0 | -1.7354E-02 | 0 | 0 | 0 | 0 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.2002E-01 | 2.9844E-01 | 1.7211E-01 | -1.5675E-01 | -5.5723E-01 | -1.1044E+00 | -1.3435E+00 |
| 2 | -3.1578E-01 | -4.3609E-01 | -5.3714E-01 | -5.27E-01 | -4.2967E-01 | -1.7885E-01 | 1.9798E-01 |
| 3 | -3.6295E-01 | -1.5952E+00 | -2.6429E+00 | -3.0352E+00 | -2.6985E+00 | -1.6815E+00 | -2.3513E-01 |
| 4 | -2.0188E-01 | 1.1332E-01 | 6.3612E-01 | 1.0675E+00 | 1.0887E+00 | 6.6992E-01 | -2.5211E-01 |
| 5 | 6.215E-02 | -2.7962E-01 | -5.5445E-01 | -8.1833E-01 | -5.6355E-01 | -1.4285E-01 | 5.6397E-01 |
| 6 | 1.0264E-01 | 1.6369E-01 | 4.9772E-01 | 8.9156E-01 | 1.3289E+00 | 1.2559E+00 | 7.2358E-01 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -1.3903E+00 | -4.7866E-01 | 1.2454E+00 | 3.9468E+00 |
| 2 | 6.9973E-01 | 1.3627E+00 | 1.901E+00 | 2.1759E+00 |
| 3 | 1.4968E+00 | 3.297E+00 | 4.9268E+00 | 6.3609E+00 |
| 4 | -1.5152E+00 | -2.9952E+00 | -4.478E+00 | -5.4259E+00 |
| 5 | 9.1798E-01 | 8.9975E-01 | 6.8076E-02 | -2.022E+00 |
| 6 | -5.3776E-01 | -2.2612E+00 | -4.4947E+00 | -7.3205E+00 |
| 7 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 0.556 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
