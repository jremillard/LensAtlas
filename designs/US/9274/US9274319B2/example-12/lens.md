# Miniature camera lens, 5 elements, 3.81 mm, f/2.01

- lens: US9274319B2/example-12
- source: US9274319B2
- example: Example 12, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.01
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.81 mm at f/2.01, with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.262 | air | stop |
| 2 | 1.36442 | 0.639 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 42.90783 | 0.125 | air | asphere |
| 4 | -2.70075 | 0.275 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 81.85147 | 0.249 | air | asphere |
| 6 | 4.30365 | 0.28 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 7.53886 | 0.369 | air | asphere |
| 8 | -1.96839 | 0.525 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.07644 | 0.485 | air | asphere |
| 10 | -11.93508 | 0.354 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.84816 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.23069285 | -2.380604E-01 | 1.2419921E+00 | -3.3688527E+00 | 2.0298762E+01 | -9.469238E+01 | 2.3426779E+02 | -3.02896E+02 |
| 3 | -11.000008 | -7.9573008E-01 | 1.3885198E+01 | -1.2702593E+02 | 6.9101126E+02 | -2.3425331E+03 | 5.0709516E+03 | -6.9556827E+03 |
| 4 | -1.057861729 | 3.4641512E-01 | 3.3192039E-01 | -4.5781706E+00 | 8.3851163E+00 | 1.59176E+00 | 2.8146048E+00 | -7.8284118E+01 |
| 5 | 9.000009 | -9.2477651E-02 | 8.9189913E-01 | -2.1744271E-01 | -9.2660514E-01 | -2.3303626E+00 | -1.0367032E+01 | 5.1780994E+01 |
| 6 | 2.2671936 | -7.6199665E-02 | -3.9244545E-01 | -1.331137E+00 | 9.0097115E+00 | -1.7030212E+01 | 1.5795429E+01 | -2.8702286E+01 |
| 7 | 8.2122756 | 3.734924E-02 | -3.3368966E-01 | -7.2065218E-01 | 2.6548511E+00 | -1.7779146E+00 | 4.6976965E+00 | -2.8090336E+01 |
| 8 | 0.754534 | 2.4935506E-01 | -8.348407E+00 | 7.1388222E+01 | -3.0968218E+02 | 7.9993295E+02 | -1.2692832E+03 | 1.1501132E+03 |
| 9 | -1.98034463 | 2.3614818E-01 | -2.667402E+00 | 1.1691275E+01 | -2.921274E+01 | 4.222135E+01 | -2.9657864E+01 | -2.9055932E+00 |
| 10 | -11.000032 | -3.6491284E-01 | 1.9441855E-01 | 1.8692083E-01 | -6.1775797E-02 | -1.2692401E-01 | -2.0209953E-01 | 5.1207881E-01 |
| 11 | -0.87455124 | -5.8379722E-01 | 4.8697271E-01 | 2.1799281E-02 | -1.3459927E-01 | -1.4897639E-01 | 2.7472673E-01 | -1.9214064E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 1.4692552E+02 | 1.2740212E+02 | -2.601623E+02 | 1.9479308E+02 | -7.7310333E+01 | 1.3786763E+01 |
| 3 | 5.638904E+03 | -1.9802876E+03 | -5.6339009E+02 | 7.4558845E+02 | -1.8912672E+02 | -1.5421209E+00 |
| 4 | 1.4232581E+02 | -6.8779874E+01 | -7.6362937E+00 | -4.7643561E+01 | 8.3010445E+01 | -3.1743271E+01 |
| 5 | -3.2140369E+01 | -7.6691349E+01 | 9.0154866E+01 | 2.6482694E+01 | -7.094633E+01 | 2.4582863E+01 |
| 6 | 6.0637353E+01 | -6.0335334E+01 | 7.7436809E+01 | -1.7083244E+02 | 1.8258159E+02 | -6.7209507E+01 |
| 7 | 5.4714461E+01 | -5.5326973E+01 | 5.441942E+01 | -6.4136411E+01 | 4.7249923E+01 | -1.3530469E+01 |
| 8 | -3.5967408E+02 | -3.5438251E+02 | 4.1475469E+02 | -1.3609676E+02 | -9.0025917E+00 | 1.0055197E+01 |
| 9 | 2.2496993E+01 | -1.6229965E+01 | 3.3501082E+00 | 1.360784E+00 | -8.1711446E-01 | 1.2022703E-01 |
| 10 | -3.6786237E-01 | 9.9417768E-02 | 1.3382468E-02 | -1.7581966E-02 | 5.1468751E-03 | -5.7080172E-04 |
| 11 | 1.2998945E-01 | -1.0815188E-01 | 6.8453592E-02 | -2.6152539E-02 | 5.4265135E-03 | -4.7393917E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00023 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.047 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
