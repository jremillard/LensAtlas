# Miniature camera lens, 5 elements, 3.04 mm, f/2.4

- lens: US10088653B2/example-7
- source: US10088653B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.4
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.04 mm at f/2.4, with a half field
of 42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1436 | 0.3745 | 1.5 / 81.6 | element 1, asphere |
| 2 | 3.3691 | 0.21 | air | asphere |
| 3 | -6.6392 | 0.4107 | 1.54 / 56.1 | element 2, asphere |
| 4 | -2.1591 | 0.1452 | air | asphere |
| 5 | -1.26 | 0.2396 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.206 | 0.2291 | air | asphere |
| 7 | -17.4637 | 0.8137 | 1.54 / 56.1 | element 4, asphere |
| 8 | -1.2383 | 0.299 | air | asphere |
| 9 | 2.8243 | 0.2151 | 1.54 / 56.1 | element 5, asphere |
| 10 | 0.7236 | 0.202 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.5097 | air |  |
| 13 | infinity | -0.000602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2638 | 1.5152E-01 | 7.9865E-02 | -3.281E-03 | -4.2139E-01 | -9.7246E-01 | 1.3018E+01 | -2.0351E+01 |
| 2 | -4.4883 | 4.927E-02 | -3.467E-01 | 2.5343E+00 | -1.1709E+01 | 1.9914E+01 | -9.124E-01 | -3.4259E+01 |
| 3 | -14.5156 | -7.2034E-02 | -1.31E+00 | 8.6111E+00 | -3.3999E+01 | 4.6487E+01 | 2.788E+01 | -1.0201E+02 |
| 4 | -21.0165 | -3.6831E-01 | 2.4541E-01 | -1.1274E+00 | 2.3862E+00 | -2.9009E+00 | -6.4539E+00 | 1.5447E+01 |
| 5 | -1.2194 | -3.6494E-01 | 9.7843E-01 | -2.8874E+00 | 3.5786E+00 | -4.6788E+00 | 7.3372E+00 | -2.288E+00 |
| 6 | -3.7836 | -3.2166E-01 | 6.2958E-01 | -9.6993E-01 | 1.1019E+00 | -1.297E+00 | 1.6202E+00 | -7.2142E-01 |
| 7 | 283.8064 | -1.5494E-01 | -3.3738E-01 | 1.2266E+00 | -3.2601E+00 | 5.0588E+00 | -4.1832E+00 | 1.3911E+00 |
| 8 | -3.0058 | -4.8505E-02 | -1.8908E-01 | 1.4891E-01 | -4.9689E-02 | 4.2559E-03 | 6.3776E-03 | -3.2073E-03 |
| 9 | -213.8123 | -8.1646E-01 | 6.8353E-01 | -3.0577E-01 | 8.4554E-02 | -1.4547E-02 | 1.4518E-03 | -6.6509E-05 |
| 10 | -6.5154 | -3.6266E-01 | 3.2895E-01 | -1.841E-01 | 6.4921E-02 | -1.419E-02 | 1.7459E-03 | -9.1822E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | lens table of Example 7 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | lens table of Example 7 in text.md |
| f_element2 | focal length of element 2 in air |  | 5.68 | mm | 0.0454 | printed | lens table of Example 7 in text.md |
| f_element3 | focal length of element 3 in air |  | -5.1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.4 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.85 | mm | 0.0148 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  5.74072), `f_element5` (calculated -1.86867). The patent means something else, or the number was
  misread.
