# Camera lens, 8 elements, 5.45 mm

- lens: US12601893B2/example-9
- source: US12601893B2
- example: Example 9, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: not given
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 16 aspheric surfaces. The focal length is 5.45 mm, with a half field of 41.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.153 | 0.784 | 1.544 / 56 | element 1, asphere |
| 2 | 7.384 | 0.16 | air | asphere |
| 3 | 10.074 | 0.21 | 1.68 / 18.2 | element 2, asphere |
| 4 | 4.629 | 0.149 | air | asphere |
| 5 | 5.454 | 0.378 | 1.535 / 55.7 | element 3, asphere |
| 6 | 21.207 | 0.451 | air | asphere |
| 7 | 21.821 | 0.235 | 1.635 / 24 | element 4, asphere |
| 8 | 18.244 | 0.423 | air | asphere |
| 9 | 7.039 | 0.22 | 1.567 / 37.4 | element 5, asphere |
| 10 | 5.631 | 0.332 | air | asphere |
| 11 | 8.422 | 0.234 | 1.544 / 56 | element 6, asphere |
| 12 | -8.191 | 0.256 | air | asphere |
| 13 | -9.296 | 0.404 | 1.671 / 19.2 | element 7, asphere |
| 14 | -8.751 | 0.46 | air | asphere |
| 15 | 15.974 | 0.36 | 1.535 / 55.7 | element 8, asphere |
| 16 | 1.555 | 0.25 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.167 | 2.263E-02 | -2.546E-02 | 1.318E-01 | -4.416E-01 | 9.322E-01 | -1.328E+00 | 1.322E+00 |
| 2 | -43.628 | -2.546E-02 | 1.407E-01 | -6.734E-01 | 2.034E+00 | -4.143E+00 | 5.889E+00 | -5.976E+00 |
| 3 | 34.383 | -2.723E-02 | 6.14E-03 | 3.914E-01 | -2.2E+00 | 7.048E+00 | -1.488E+01 | 2.164E+01 |
| 4 | 12.266 | 2.616E-03 | -6.401E-01 | 7.147E+00 | -4.535E+01 | 1.881E+02 | -5.366E+02 | 1.082E+03 |
| 5 | 10.421 | -4.598E-03 | -3.351E-01 | 3.007E+00 | -1.638E+01 | 5.979E+01 | -1.516E+02 | 2.729E+02 |
| 6 | 83.655 | -2.432E-02 | 6.677E-02 | -4.781E-01 | 2.521E+00 | -9.469E+00 | 2.52E+01 | -4.76E+01 |
| 7 | -83.98 | -9.781E-02 | 4.426E-01 | -3.708E+00 | 1.954E+01 | -6.936E+01 | 1.712E+02 | -3.011E+02 |
| 8 | -71.576 | -9.899E-02 | 4.056E-01 | -2.645E+00 | 1.102E+01 | -3.097E+01 | 6.06E+01 | -8.45E+01 |
| 9 | -21.206 | -1.82E-01 | 4.373E-01 | -1.382E+00 | 3.522E+00 | -6.756E+00 | 9.566E+00 | -9.94E+00 |
| 10 | 2.563 | -2.57E-01 | 4.964E-01 | -1.126E+00 | 1.948E+00 | -2.535E+00 | 2.488E+00 | -1.817E+00 |
| 11 | -3.682 | -7.19E-02 | 1.587E-01 | -3.295E-02 | -4.899E-01 | 1.035E+00 | -1.196E+00 | 9.354E-01 |
| 12 | -10.018 | 1.226E-01 | -6.878E-02 | 6.14E-02 | -1.396E-01 | 1.669E-01 | -1.14E-01 | 4.986E-02 |
| 13 | -0.154 | 2.795E-01 | -4.467E-01 | 4.404E-01 | -3.613E-01 | 2.596E-01 | -1.488E-01 | 6.284E-02 |
| 14 | 0.237 | 2.344E-01 | -3.074E-01 | 2.312E-01 | -1.415E-01 | 7.948E-02 | -3.737E-02 | 1.315E-02 |
| 15 | 1.195 | -2.879E-01 | 3.225E-01 | -2.682E-01 | 1.479E-01 | -5.454E-02 | 1.397E-02 | -2.559E-03 |
| 16 | -11.354 | -1.599E-01 | 1.575E-01 | -1.198E-01 | 6.669E-02 | -2.664E-02 | 7.602E-03 | -1.555E-03 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | -9.356E-01 | 4.735E-01 | -1.699E-01 | 4.222E-02 | -6.897E-03 | 6.664E-04 | -2.884E-05 |
| 2 | 4.38E+00 | -2.321E+00 | 8.795E-01 | -2.322E-01 | 4.053E-02 | -4.199E-03 | 1.955E-04 |
| 3 | -2.211E+01 | 1.595E+01 | -8.052E+00 | 2.771E+00 | -6.158E-01 | 7.915E-02 | -4.422E-03 |
| 4 | -1.563E+03 | 1.626E+03 | -1.205E+03 | 6.209E+02 | -2.113E+02 | 4.271E+01 | -3.879E+00 |
| 5 | -3.526E+02 | 3.276E+02 | -2.166E+02 | 9.941E+01 | -3.006E+01 | 5.384E+00 | -4.322E-01 |
| 6 | 6.436E+01 | -6.25E+01 | 4.331E+01 | -2.095E+01 | 6.735E+00 | -1.295E+00 | 1.128E-01 |
| 7 | 3.82E+02 | -3.504E+02 | 2.303E+02 | -1.057E+02 | 3.219E+01 | -5.84E+00 | 4.779E-01 |
| 8 | 8.509E+01 | -6.205E+01 | 3.247E+01 | -1.189E+01 | 2.895E+00 | -4.212E-01 | 2.774E-02 |
| 9 | 7.547E+00 | -4.159E+00 | 1.639E+00 | -4.489E-01 | 8.095E-02 | -8.621E-03 | 4.096E-04 |
| 10 | 9.693E-01 | -3.698E-01 | 9.816E-02 | -1.735E-02 | 1.885E-03 | -1.062E-04 | 1.901E-06 |
| 11 | -5.208E-01 | 2.08E-01 | -5.89E-02 | 1.151E-02 | -1.473E-03 | 1.108E-04 | -3.715E-06 |
| 12 | -1.479E-02 | 3.039E-03 | -4.323E-04 | 4.151E-05 | -2.543E-06 | 8.808E-08 | -1.269E-09 |
| 13 | -1.896E-02 | 4.049E-03 | -6.049E-04 | 6.159E-05 | -4.054E-06 | 1.545E-07 | -2.566E-09 |
| 14 | -3.308E-03 | 5.874E-04 | -7.287E-05 | 6.175E-06 | -3.404E-07 | 1.1E-08 | -1.58E-10 |
| 15 | 3.404E-04 | -3.302E-05 | 2.313E-06 | -1.14E-07 | 3.753E-09 | -7.407E-11 | 6.628E-13 |
| 16 | 2.29E-04 | -2.423E-05 | 1.822E-06 | -9.498E-08 | 3.257E-09 | -6.604E-11 | 5.992E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Half of the picture diagonal: 5.107 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to A30 and are printed with four digits. This is too coarse for the rim:
  rays more than about 0.7 mm from the axis do not meet sharply.
- A4 of surface 11 is printed as "-7190E-02", without the decimal point. It is -7.190E-02: rays then
  meet within a few micrometres.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
