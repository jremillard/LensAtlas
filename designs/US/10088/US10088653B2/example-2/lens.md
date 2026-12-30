# Miniature camera lens, 5 elements, 3.13 mm, f/2.4

- lens: US10088653B2/example-2
- source: US10088653B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.4
- half_field_deg: 44.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.13 mm at f/2.4, with a half field
of 44.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2297 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.026 | 0.4542 | 1.5 / 81.6 | element 1, asphere |
| 2 | 2.486 | 0.2029 | air | asphere |
| 3 | -272.054 | 0.2181 | 1.54 / 56.1 | element 2, asphere |
| 4 | -20.0575 | 0.2676 | air | asphere |
| 5 | -111.9075 | 0.2304 | 1.64 / 23.5 | element 3, asphere |
| 6 | 5.2634 | 0.299 | air | asphere |
| 7 | 3.706 | 0.6616 | 1.54 / 56.1 | element 4, asphere |
| 8 | -1.2901 | 0.2625 | air | asphere |
| 9 | -0.7922 | 0.24 | 1.54 / 56.1 | element 5, asphere |
| 10 | 172.8736 | 0.2053 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.3336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1934 | 1.0317E-01 | 9.513E-01 | -7.7813E+00 | 3.8895E+01 | -1.0986E+02 | 1.6427E+02 | -1.0105E+02 |
| 2 | -24.2076 | 1.8801E-01 | -3.0722E-01 | -7.9883E-01 | 7.0926E+00 | -2.752E+01 | 3.9419E+01 | -1.5973E+01 |
| 3 | -1.0154 | -2.794E-01 | 1.2863E+00 | -1.4384E+01 | 7.5291E+01 | -2.2347E+02 | 3.3796E+02 | -1.8718E+02 |
| 4 | -112.6261 | -1.9976E-01 | -6.6446E-01 | 8.5894E+00 | -5.3083E+01 | 1.7463E+02 | -2.9376E+02 | 2.1107E+02 |
| 5 | -150.0124 | -6.5552E-01 | 5.6711E-01 | 6.0565E-01 | -1.1178E+01 | 3.6173E+01 | -5.3029E+01 | 3.0089E+01 |
| 6 | 4.347 | -6.7234E-01 | 1.011E+00 | -1.888E+00 | 2.4685E+00 | -1.5793E+00 | 4.3804E-01 | -4.4434E-02 |
| 7 | -7.6019 | -2.2896E-01 | 2.1485E-01 | -2.7488E-01 | 1.4744E-01 | -1.8371E-02 | -6.1882E-03 | 1.3253E-03 |
| 8 | -10.4429 | -3.8139E-01 | 7.2565E-01 | -6.5147E-01 | 3.2064E-01 | -8.856E-02 | 1.2709E-02 | -7.3129E-04 |
| 9 | -1.1568 | 2.2123E-01 | -5.2748E-02 | 6.0959E-03 | -3.4383E-04 | 8.7118E-06 | 1.253E-08 | 1.4964E-08 |
| 10 | -0.972 | 1.2951E-02 | -2.7415E-02 | 6.3843E-03 | -6.2065E-04 | 2.7847E-05 | -5.3167E-07 | 2.4002E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 39.65 | mm | 0.317 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -7.79 | mm | 0.0623 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.84 | mm | 0.0147 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.44 | mm | 0.0115 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A14 of surface 10 is printed as -5.3167E-02. That is a misprint for E-07: the nearly equal
  examples 4 and 9 of the patent have -5.3377E-07 and -5.2283E-07.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  40.0878), `f_element4` (calculated 1.85846), `f_element5` (calculated -1.45964). The patent means
  something else, or the number was misread.
- The paraxial focus is up to 0.07 mm in front of the printed image plane. The indices are printed
  with two decimals only, which explains it.
