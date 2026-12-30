# Miniature camera lens, 4 elements, 4.927 mm, f/2.8

- lens: US8514503B2/example-2
- source: US8514503B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.927
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
4.927 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.519 | 0.687 | 1.51 / 56.45 | element 1, asphere |
| 3 | -10.244 | 0.102 | air | asphere |
| 4 | -11.741 | 0.417 | 1.614 / 25.3 | element 2, asphere |
| 5 | 3.987 | 0.879 | air | asphere |
| 6 | -3.23 | 1.157 | 1.534 / 55.89 | element 3, asphere |
| 7 | -1.619 | 0.225 | air | asphere |
| 8 | 100 | 0.625 | 1.534 / 55.89 | element 4, asphere |
| 9 | 1.744 | 0.547 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.14 |  |
| 11 | infinity | 0.445 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.76606846 | 3.22825E-03 | 1.501827E-02 | 3.846796E-02 | -8.440746E-02 | 8.352447E-02 | -2.21805E-02 | 2.810002E-02 | -5.040044E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 98 | -5.398933E-03 | 7.91822E-02 | -7.94468E-02 | 5.074747E-03 | 7.568037E-02 | -1.176186E-01 | -3.362237E-02 | 6.312976E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 48.411473 | 9.926913E-03 | 4.593369E-02 | -3.243205E-02 | 7.152448E-02 | -1.05904E-01 | -7.873908E-02 | 9.297672E-02 | 1.451813E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 14.522076 | 3.441497E-02 | -6.802114E-02 | 1.578323E-01 | -1.071641E-01 | -3.107251E-02 | 2.648933E-02 | 2.791601E-02 | -1.28071E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 6.7745258 | -9.207931E-04 | -4.625123E-02 | 1.865629E-02 | -9.40219E-03 | -3.791022E-02 | 1.024712E-02 | 3.764729E-02 | -3.210327E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | -8.0327087 | -1.630446E-01 | -3.99799E-03 | 5.101168E-02 | -1.151163E-02 | -8.962309E-03 | -1.306362E-03 | 3.146917E-03 | 2.743939E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | -51 | -2.084604E-01 | 6.467303E-02 | -7.710277E-03 | 6.822721E-03 | 6.792553E-03 | -3.168994E-03 | -1.080769E-03 | 3.531437E-04 | 1.328321E-05 | 1.126175E-05 | 5.817886E-06 | 1.619563E-06 | -5.963095E-07 | -4.990195E-07 |
| 9 | -8.3761813 | -8.809985E-02 | 3.092335E-02 | -3.520502E-02 | 3.034503E-02 | -1.206956E-02 | 6.440246E-04 | 7.712796E-04 | -1.613552E-04 | 1.172131E-06 | 6.250969E-07 | -1.743494E-07 | -7.560925E-08 | 4.162646E-08 | 4.081912E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.927 | mm | 0.0197 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
