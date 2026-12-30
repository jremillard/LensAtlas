# Camera lens, 9 elements, 5.7 mm

- lens: US12571992B2/lens-table-4
- source: US12571992B2
- example: Lens table 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements and 6 aspheric surfaces. The focal length is 5.7 mm.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.174 | 0.769 | 1.544 / 56.1 | element 1, asphere |
| 2 | 4.768 | 0.085 | air | asphere |
| 3 | 6.594 | 0.25 | 1.671 / 19.4 | element 2, asphere |
| 4 | 4.588 | 0.259 | air | asphere |
| 5 | 5.432 | 0.284 | 1.661 / 20.4 | element 3, asphere |
| 6 | 5.802 | 0.178 | air | asphere |
| 7 | 9.747 | 0.319 | 1.544 / 56.1 | element 4, asphere |
| 8 | 34.238 | 0.094 | air | asphere |
| 9 | -8.72 | 0.341 | 1.567 / 38 | element 5, asphere |
| 10 | -9.595 | 0.23 | air | asphere |
| 11 | 14.417 | 0.34 | 1.64 / 23.5 | element 6, asphere |
| 12 | 6.283 | 0.058 | air | asphere |
| 13 | 5.11 | 0.45 | 1.64 / 23.5 | element 7, asphere |
| 14 | 8.569 | 0.544 | air | asphere |
| 15 | 4.164 | 0.658 | 1.544 / 56.1 | element 8, asphere |
| 16 | 126.915 | 0.627 | air | asphere |
| 17 | -7.275 | 0.525 | 1.535 / 56.1 | element 9, asphere |
| 18 | 4.572 | 0.12 | air | asphere |
| 19 | infinity | 0.11 | 1.518 / 64.2 |  |
| 20 | infinity | 0.76 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.04351 | 4.189E-03 | 1.472E-02 | -2.86E-01 | 1.613E+00 | -4.969E+00 | 9.723E+00 | -1.291E+01 |
| 2 | -6.401 | -4.726E-02 | 3.062E-01 | -2.004E+00 | 8.715E+00 | -2.524E+01 | 5.054E+01 | -7.186E+01 |
| 3 | 2.695 | -5.76E-02 | 2.824E-01 | -1.675E+00 | 7.444E+00 | -2.25E+01 | 4.753E+01 | -7.182E+01 |
| 4 | 0.8197 | 2.184E-02 | -4.803E-01 | 4.269E+00 | -2.279E+01 | 8.312E+01 | -2.143E+02 | 3.977E+02 |
| 5 | -1 | -4.767E-02 | 3.873E-02 | 3.35E-01 | -3.861E+00 | 1.857E+01 | -5.304E+01 | 9.946E+01 |
| 6 | -1 | -5.477E-02 | 1.833E-01 | -1.117E+00 | 4.514E+00 | -1.234E+01 | 2.355E+01 | -3.212E+01 |
| 7 | -12.7 | -2.418E-02 | 2.396E-02 | -2.086E-01 | 7.587E-01 | -1.689E+00 | 2.499E+00 | -2.554E+00 |
| 8 | -10.09 | 1.034E-02 | -4.403E-02 | 5.415E-03 | 6.05E-02 | -9.362E-02 | 7.644E-02 | -4.181E-02 |
| 9 | -0.5404 | 4.679E-02 | -1.137E-01 | 2.88E-01 | -7.387E-01 | 1.398E+00 | -1.802E+00 | 1.605E+00 |
| 10 | -8.442 | -4.16E-03 | 7.605E-02 | -4.166E-01 | 1.12E+00 | -1.961E+00 | 2.393E+00 | -2.087E+00 |
| 11 | -2.708 | -3.659E-02 | 5.117E-02 | -1.231E-01 | 1.814E-01 | -1.804E-01 | 1.26E-01 | -6.285E-02 |
| 12 | -1 | -8.105E-02 | 8.135E-02 | -1.021E-01 | 9.8E-02 | -6.782E-02 | 3.4E-02 | -1.252E-02 |
| 13 | -1 | -8.668E-02 | 9.182E-02 | -1.302E-01 | 1.496E-01 | -1.256E-01 | 7.549E-02 | -3.267E-02 |
| 14 | -1 | -4.927E-02 | 3.228E-02 | -3.401E-02 | 3.432E-02 | -2.61E-02 | 1.402E-02 | -5.324E-03 |
| 15 | -1.912 | -3.622E-02 | 2.709E-03 | 1.218E-02 | -1.849E-02 | 1.311E-02 | -5.755E-03 | 1.701E-03 |
| 16 | -2.674 | -2.022E-02 | 7.82E-03 | 3.388E-03 | -7.812E-03 | 4.915E-03 | -1.76E-03 | 4.143E-04 |
| 17 | -1 | -8.825E-02 | 5.702E-02 | -2.323E-02 | 6.564E-03 | -1.301E-03 | 1.842E-04 | -1.898E-05 |
| 18 | -1 | -8.67E-02 | 5.295E-02 | -2.375E-02 | 7.426E-03 | -1.623E-03 | 2.518E-04 | -2.812E-05 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 1.201E+01 | -7.923E+00 | 3.692E+00 | -1.189E+00 | 2.517E-01 | -3.152E-02 | 1.77E-03 |
| 2 | 7.351E+01 | -5.423E+01 | 2.857E+01 | -1.047E+01 | 2.536E+00 | -3.647E-01 | 2.357E-02 |
| 3 | 7.848E+01 | -6.202E+01 | 3.506E+01 | -1.38E+01 | 3.591E+00 | -5.546E-01 | 3.846E-02 |
| 4 | -5.362E+02 | 5.248E+02 | -3.689E+02 | 1.812E+02 | -5.904E+01 | 1.146E+01 | -1.002E+00 |
| 5 | -1.28E+02 | 1.151E+02 | -7.234E+01 | 3.11E+01 | -8.71E+00 | 1.43E+00 | -1.042E-01 |
| 6 | 3.167E+01 | -2.261E+01 | 1.157E+01 | -4.135E+00 | 9.807E-01 | -1.387E-01 | 8.855E-03 |
| 7 | 1.825E+00 | -9.084E-01 | 3.092E-01 | -6.903E-02 | 9.312E-03 | -6.305E-04 | 1.161E-05 |
| 8 | 1.686E-02 | -5.191E-03 | 1.196E-03 | -1.925E-04 | 1.938E-05 | -9.968E-07 | 1.445E-08 |
| 9 | -1.006E+00 | 4.467E-01 | -1.397E-01 | 3.009E-02 | -4.242E-03 | 3.525E-04 | -1.308E-05 |
| 10 | 1.312E+00 | -5.951E-01 | 1.924E-01 | -4.319E-02 | 6.391E-03 | -5.603E-04 | 2.203E-05 |
| 11 | 2.224E-02 | -5.403E-03 | 8.343E-04 | -6.453E-05 | -1.065E-06 | 6.08E-07 | -3.39E-08 |
| 12 | 3.414E-03 | -6.881E-04 | 1.012E-04 | -1.057E-05 | 7.429E-07 | -3.158E-08 | 6.138E-10 |
| 13 | 1.024E-02 | -2.32E-03 | 3.757E-04 | -4.238E-05 | 3.161E-06 | -1.401E-07 | 2.795E-09 |
| 14 | 1.443E-03 | -2.797E-04 | 3.847E-05 | -3.667E-06 | 2.304E-07 | -8.588E-09 | 1.439E-10 |
| 15 | -3.504E-04 | 5.087E-05 | -5.189E-06 | 3.639E-07 | -1.672E-08 | 4.527E-10 | -5.479E-12 |
| 16 | -6.742E-05 | 7.715E-06 | -6.185E-07 | 3.397E-08 | -1.215E-09 | 2.546E-11 | -2.363E-13 |
| 17 | 1.435E-06 | -7.952E-08 | 3.193E-09 | -9.035E-11 | 1.708E-12 | -1.936E-14 | 9.954E-17 |
| 18 | 2.281E-06 | -1.344E-07 | 5.692E-09 | -1.686E-10 | 3.312E-12 | -3.876E-14 | 2.043E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the aspheric terms with four digits. The high ones cancel each other at full
  aperture, so the lost digits blur the image by 10 to 100 um there. At half aperture real rays meet
  well.
