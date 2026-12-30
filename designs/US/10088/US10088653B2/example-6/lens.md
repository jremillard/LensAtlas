# Miniature camera lens, 5 elements, 3.13 mm, f/2.4

- lens: US10088653B2/example-6
- source: US10088653B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.4
- half_field_deg: 43.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.13 mm at f/2.4, with a half field
of 43.8 degrees.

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
- Half field: 43.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.16 | 0.3694 | 1.5 / 81.6 | element 1, asphere |
| 2 | 3.4848 | 0.2632 | air | asphere |
| 3 | -13.0998 | 0.3324 | 1.54 / 56.1 | element 2, asphere |
| 4 | -2.4528 | 0.1186 | air | asphere |
| 5 | -1.4621 | 0.2207 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.0542 | 0.2765 | air | asphere |
| 7 | -15.7758 | 0.8514 | 1.54 / 56.1 | element 4, asphere |
| 8 | -1.1523 | 0.1793 | air | asphere |
| 9 | 4.5206 | 0.3473 | 1.54 / 56.1 | element 5, asphere |
| 10 | 0.7353 | 0.21 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.00435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.4637 | 1.4444E-01 | 2.8303E-02 | 1.5099E-01 | -5.3288E-02 | -2.1196E+00 | 7.1098E+00 | -7.9509E+00 |
| 2 | -1.9582 | 4.4079E-02 | -4.0336E-01 | 2.7093E+00 | -1.108E+01 | 1.9302E+01 | -8.7128E+00 | -1.3731E+01 |
| 3 | -765.6195 | -7.4643E-02 | -1.387E+00 | 8.8838E+00 | -3.2297E+01 | 4.2932E+01 | 2.0387E+01 | -8.6639E+01 |
| 4 | -12.6619 | -2.6888E-01 | 2.2388E-01 | -1.478E+00 | 2.2985E+00 | -2.0891E+00 | -5.9371E+00 | 5.6348E+00 |
| 5 | -1.4541 | -3.6912E-01 | 9.6711E-01 | -2.6027E+00 | 3.4929E+00 | -6.5408E+00 | 5.4324E+00 | -1.3152E+00 |
| 6 | -4.7413 | -3.0348E-01 | 6.4859E-01 | -1.0067E+00 | 1.0233E+00 | -1.3629E+00 | 1.6177E+00 | -5.9749E-01 |
| 7 | -12.2202 | -1.5544E-01 | -3.2089E-01 | 1.2261E+00 | -3.2918E+00 | 5.0663E+00 | -4.2456E+00 | 1.4446E+00 |
| 8 | -1.6138 | -9.8909E-03 | -1.5896E-01 | 1.4333E-01 | -5.3794E-02 | 4.9543E-03 | 7.3177E-03 | -2.8283E-03 |
| 9 | -247.1199 | -7.7943E-01 | 6.8063E-01 | -3.1067E-01 | 8.4727E-02 | -1.3845E-02 | 1.3193E-03 | -1.2064E-04 |
| 10 | -4.8332 | -3.4877E-01 | 3.2328E-01 | -1.8556E-01 | 6.5793E-02 | -1.4104E-02 | 1.6665E-03 | -8.3507E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | lens table of Example 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.32 | mm | 0.0266 | printed | lens table of Example 6 in text.md |
| f_element2 | focal length of element 2 in air |  | 5.47 | mm | 0.0438 | printed | lens table of Example 6 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.6 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.23 | mm | 0.0178 | printed | lens table of Example 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.66 | mm | 0.0133 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  5.52812), `f_element4` (calculated 2.25598), `f_element5` (calculated -1.68023). The patent means
  something else, or the number was misread.
