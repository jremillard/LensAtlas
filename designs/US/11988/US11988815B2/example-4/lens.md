# Miniature camera lens, 6 elements, 2.92 mm, f/2

- lens: US11988815B2/example-4
- source: US11988815B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 2.92 mm at f/2, with a half field of 47.5
degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air |  |
| 2 | 2.0579 | 0.4965 | 1.535 / 55.69 | element 1, asphere |
| 3 | 10.4315 | 0.3374 | air | asphere |
| 4 | -100.5008 | 0.4971 | 1.535 / 55.69 | element 2, asphere |
| 5 | -3.6061 | 0.2652 | air | asphere |
| 6 | -1.3121 | 0.2632 | 1.671 / 19.24 | element 3, asphere |
| 7 | -3.8372 | 0.055 | air | asphere |
| 8 | 13.1749 | 0.5438 | 1.544 / 55.93 | element 4, asphere |
| 9 | -1.9908 | 0.05 | air | asphere |
| 10 | 16.2309 | 0.329 | 1.671 / 19.24 | element 5, asphere |
| 11 | -26.5528 | 0.1156 | air | asphere |
| 12 | 1.0117 | 0.42 | 1.614 / 25.59 | element 6, asphere |
| 13 | 0.6922 | 0.5417 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4225 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2.481448E+00 | -8.121734E-02 | 5.617163E-01 | -7.467321E+00 | 4.656903E+01 | -1.668789E+02 | 3.447753E+02 | -3.863074E+02 | 1.896586E+02 | -1.228212E+01 |
| 3 | 0.000000E+00 | -9.055882E-02 | 1.226056E-01 | -2.915358E+00 | 2.050429E+01 | -8.266021E+01 | 1.960405E+02 | -2.724284E+02 | 2.057000E+02 | -6.527357E+01 |
| 4 | 0.000000E+00 | -2.327245E-01 | 1.249551E+00 | -8.533576E+00 | 3.024657E+01 | -6.422966E+01 | 7.965153E+01 | -5.521017E+01 | 1.998653E+01 | -3.539424E+00 |
| 5 | 0.000000E+00 | -6.361501E-02 | -1.349750E+00 | 1.034632E+01 | -4.386716E+01 | 1.095680E+02 | -1.688272E+02 | 1.570866E+02 | -8.042072E+01 | 1.728385E+01 |
| 6 | 0.000000E+00 | -3.423649E-01 | -2.574765E-01 | 8.189498E+00 | -3.775432E+01 | 9.256835E+01 | -1.381257E+02 | 1.257867E+02 | -6.394692E+01 | 1.381923E+01 |
| 7 | 0.000000E+00 | -1.742273E-01 | -6.982851E-02 | 6.269694E-01 | -1.952771E+00 | 3.368689E+00 | -3.369216E+00 | 2.007096E+00 | -6.684162E-01 | 9.625993E-02 |
| 8 | 0.000000E+00 | 4.283927E-01 | -8.381816E-01 | 1.194810E+00 | -1.302147E+00 | 9.744627E-01 | -4.793113E-01 | 1.478377E-01 | -2.585711E-02 | 1.948837E-03 |
| 9 | 0.000000E+00 | 3.891088E-01 | -3.957960E-02 | -2.414864E-01 | 2.052467E-01 | -7.597804E-02 | 1.221369E-02 | 3.031229E-04 | -3.706086E-04 | 3.569197E-05 |
| 10 | -1.086950E+00 | 4.260309E-01 | -5.704172E-01 | 4.500828E-01 | -2.759017E-01 | 1.263888E-01 | -3.899617E-02 | 7.387497E-03 | -7.661670E-04 | 3.314196E-05 |
| 11 | 0.000000E+00 | 3.995481E-01 | -4.615161E-01 | 2.752172E-01 | -1.133668E-01 | 3.591832E-02 | -8.637803E-03 | 1.407745E-03 | -1.318992E-04 | 5.244238E-06 |
| 12 | -2.004171E+00 | -1.579061E-01 | -9.248047E-02 | 1.585154E-01 | -1.082490E-01 | 4.310979E-02 | -1.034071E-02 | 1.464464E-03 | -1.127467E-04 | 3.639041E-06 |
| 13 | -2.411007E+00 | -1.793145E-01 | 7.167789E-02 | -9.966863E-03 | -4.706450E-03 | 2.660347E-03 | -5.870657E-04 | 6.838773E-05 | -4.152092E-06 | 1.039027E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
