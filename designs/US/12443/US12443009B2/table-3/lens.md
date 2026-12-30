# Miniature camera lens, 8 elements, 7.43 mm

- lens: US12443009B2/table-3
- source: US12443009B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.43
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.43 mm, with a half field
of 42.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.565 | 0.78 | 1.544 / 56.0 | element 1, asphere |
| 2 | 6.769 | 0.025 | air | asphere |
| 3 | 5.379 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.667 | 0.165 | air | asphere |
| 5 | 4.913 | 0.556 | 1.535 / 55.7 | element 3, asphere |
| 6 | 9.586 | 0.253 | air | asphere |
| 7 | 23.383 | 0.25 | 1.567 / 37.4 | element 4, asphere |
| 8 | 25.688 | 0.499 | air | asphere |
| 9 | 82.493 | 0.324 | 1.680 / 18.2 | element 5, asphere |
| 10 | 15.298 | 0.473 | air | asphere |
| 11 | 16.814 | 0.34 | 1.635 / 24.0 | element 6, asphere |
| 12 | 21.214 | 0.617 | air | asphere |
| 13 | 4.800 | 0.492 | 1.567 / 37.4 | element 7, asphere |
| 14 | 9.698 | 1.166 | air | asphere |
| 15 | 10.313 | 0.501 | 1.544 / 56.0 | element 8, asphere |
| 16 | 2.383 | 0.299 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.387 | 4.221E-02 | -2.77E-01 | 1.039E+00 | -2.281E+00 | 3.262E+00 | -3.219E+00 | 2.262E+00 | -1.151E+00 | 4.253E-01 | -1.131E-01 | 2.107E-02 | -2.613E-03 | 1.937E-04 | -6.492E-06 |
| 2 | 10.587 | 6.594E-02 | -5.057E-01 | 1.828E+00 | -3.983E+00 | 5.793E+00 | -5.949E+00 | 4.438E+00 | -2.434E+00 | 9.794E-01 | -2.855E-01 | 5.856E-02 | -8.004E-03 | 6.538E-04 | -2.412E-05 |
| 3 | -11.112 | 6.826E-03 | -1.251E-01 | 5.442E-01 | -1.174E+00 | 1.589E+00 | -1.503E+00 | 1.049E+00 | -5.524E-01 | 2.197E-01 | -6.475E-02 | 1.364E-02 | -1.933E-03 | 1.643E-04 | -6.304E-06 |
| 4 | -4.254 | 1.747E-02 | -1.31E-01 | 4.69E-01 | -8.96E-01 | 1.006E+00 | -6.391E-01 | 1.338E-01 | 1.352E-01 | -1.451E-01 | 7.051E-02 | -2.064E-02 | 3.731E-03 | -3.854E-04 | 1.75E-05 |
| 5 | 0.417 | -2.503E-02 | 1.612E-01 | -6.958E-01 | 1.961E+00 | -3.69E+00 | 4.818E+00 | -4.478E+00 | 3.006E+00 | -1.461E+00 | 5.093E-01 | -1.241E-01 | 2.006E-02 | -1.932E-03 | 8.386E-05 |
| 6 | -8.321 | -3.581E-02 | 1.952E-01 | -7.817E-01 | 2.064E+00 | -3.726E+00 | 4.766E+00 | -4.41E+00 | 2.976E+00 | -1.463E+00 | 5.167E-01 | -1.273E-01 | 2.072E-02 | -1.993E-03 | 8.551E-05 |
| 7 | -31.832 | -7.228E-03 | -8.709E-02 | 3.711E-01 | -1.071E+00 | 2.213E+00 | -3.272E+00 | 3.493E+00 | -2.712E+00 | 1.532E+00 | -6.23E-01 | 1.776E-01 | -3.37E-02 | 3.82E-03 | -1.957E-04 |
| 8 | -99 | -5.515E-02 | 2.588E-01 | -1.014E+00 | 2.6E+00 | -4.609E+00 | 5.964E+00 | -5.83E+00 | 4.373E+00 | -2.508E+00 | 1.077E+00 | -3.329E-01 | 6.96E-02 | -8.764E-03 | 5.003E-04 |
| 9 | 99 | -3.267E-02 | 2.705E-02 | -4.764E-01 | 2.468E+00 | -6.969E+00 | 1.25E+01 | -1.521E+01 | 1.296E+01 | -7.832E+00 | 3.345E+00 | -9.88E-01 | 1.92E-01 | -2.209E-02 | 1.14E-03 |
| 10 | -31.896 | -1.244E-01 | 5.244E-01 | -1.825E+00 | 4.099E+00 | -6.245E+00 | 6.688E+00 | -5.147E+00 | 2.876E+00 | -1.168E+00 | 3.403E-01 | -6.93E-02 | 9.352E-03 | -7.506E-04 | 2.71E-05 |
| 11 | -99 | -8.547E-02 | 2.46E-01 | -7.978E-01 | 1.73E+00 | -2.507E+00 | 2.502E+00 | -1.764E+00 | 8.907E-01 | -3.23E-01 | 8.332E-02 | -1.49E-02 | 1.754E-03 | -1.221E-04 | 3.799E-06 |
| 12 | -5.551 | -7.443E-02 | 2.695E-02 | 7.136E-02 | -1.951E-01 | 2.455E-01 | -1.938E-01 | 1.041E-01 | -3.934E-02 | 1.058E-02 | -2.011E-03 | 2.641E-04 | -2.277E-05 | 1.159E-06 | -2.638E-08 |
| 13 | 1.139 | -8.655E-02 | 7.363E-02 | -8.519E-02 | 7.239E-02 | -4.4E-02 | 1.898E-02 | -5.825E-03 | 1.276E-03 | -1.995E-04 | 2.207E-05 | -1.692E-06 | 8.575E-08 | -2.592E-09 | 3.55E-11 |
| 14 | -1.563 | -4.982E-02 | 1.835E-02 | 1.658E-03 | -1.274E-02 | 1.081E-02 | -5.178E-03 | 1.649E-03 | -3.679E-04 | 5.833E-05 | -6.539E-06 | 5E+00 | -2.566E-08 | 7.671E-10 | -1.023E-11 |
| 15 | -0.003 | -1.641E-01 | 9.402E-02 | -3.756E-02 | 1.004E-02 | -1.825E-03 | 2.328E-04 | -2.138E-05 | 1.43E-06 | -6.986E-08 | 2.465E-09 | 5.9E-09 | 1.014E-12 | -1.007E-14 | 4.53E-17 |
| 16 | -12.855 | -8.139E-02 | 4.215E-02 | -1.426E-02 | 3.212E-03 | -5.005E-04 | 5.545E-05 | -4.43E-06 | 2.559E-07 | -1.059E-08 | 3.062E-10 | -6.121E-11 | 6.98E-14 | -4.138E-16 | 6.262E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.43 | mm | 0.0297 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
