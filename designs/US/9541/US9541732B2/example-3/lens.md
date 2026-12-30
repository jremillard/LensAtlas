# Miniature camera lens, 6 elements, 2.56 mm, f/1.95

- lens: US9541732B2/example-3
- source: US9541732B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.56
- f_number: 1.95
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.56 mm at f/1.95, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0301 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1688 | 0.4439 | 1.544 / 55.9 | element 1, asphere |
| 2 | -91.5376 | 0.0602 | air | asphere |
| 3 | infinity | 0.0176 | air | stop |
| 4 | 62.9138 | 0.1699 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.3286 | 0.1092 | air | asphere |
| 6 | 6.9674 | 0.4381 | 1.544 / 55.9 | element 3, asphere |
| 7 | -9.9991 | 0.0626 | air | asphere |
| 8 | -89.7489 | 0.1702 | 1.65 / 21.4 | element 4, asphere |
| 9 | -40.2345 | 0.2289 | air | asphere |
| 10 | 63.56 | 0.4981 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.9547 | 0.1842 | air | asphere |
| 12 | -1.474 | 0.226 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.2454 | 0.25 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1518 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.60543379 | 2.2760251E-02 | 6.0509472E-02 | -1.6426336E-01 | 2.3793564E-01 | -3.40305E-01 | 0 | 0 |
| 2 | 13703.889 | 5.7510184E-02 | -9.1024051E-02 | 1.5600458E-01 | -4.3526319E-01 | 2.7561444E-01 | 0 | 0 |
| 4 | 9347.1575 | 1.1245394E-01 | 1.0408097E-01 | -1.8268186E-01 | 1.4629164E-02 | 1.275018E-01 | 0 | 0 |
| 5 | -1.73939771 | 1.1277813E-01 | 3.0737916E-01 | 3.1982921E-01 | -1.9916112E+00 | 4.0378858E+00 | 0 | 0 |
| 6 | 109.53273 | -1.2566577E-01 | -1.8828168E-01 | 5.3801258E-01 | -6.5896349E-01 | -1.4165638E+00 | 0 | 0 |
| 7 | 181.31842 | -2.2009076E-01 | -2.047814E-01 | 1.0330486E-01 | -6.7783293E-01 | -1.6136738E-01 | 0 | 0 |
| 8 | 6003.7105 | -4.3126671E-01 | -3.5758377E-01 | 2.5857895E-01 | 9.2172966E-02 | -1.206669E+00 | 0 | 0 |
| 9 | -1641.6626 | -3.8336147E-01 | -1.4282321E-01 | 1.0236929E-01 | 1.4764498E-01 | -2.8883926E-01 | 0 | 0 |
| 10 | -74791.179 | -1.2979717E-01 | -2.5193445E-01 | 1.6243053E+00 | -5.436818E+00 | 9.0274339E+00 | -7.6693111E+00 | 2.0405483E+00 |
| 11 | -5.2971678 | -1.6761197E-01 | 1.6526311E-02 | 5.9668008E-01 | -5.9889704E-01 | -1.6292783E-01 | 3.6607872E-01 | -1.077766E-01 |
| 12 | -2.8605342 | -5.7011116E-01 | 7.4616023E-01 | -7.1061198E-01 | 2.649266E-01 | 5.9416033E-02 | 7.124337E-02 | -8.3526686E-02 |
| 13 | -13.464866 | -2.9399831E-01 | 3.65496E-01 | -3.1765136E-01 | 1.696208E-01 | -6.2173881E-02 | 1.4920982E-02 | -1.6748761E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.56 | mm | 0.0102 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.57 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
