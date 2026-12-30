# Miniature camera lens, 8 elements, 7.41 mm

- lens: US12443009B2/table-5
- source: US12443009B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.41
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.41 mm, with a half field
of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.566 | 0.827 | 1.544 / 56.0 | element 1, asphere |
| 2 | 6.783 | 0.025 | air | asphere |
| 3 | 4.797 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.260 | 0.186 | air | asphere |
| 5 | 5.257 | 0.538 | 1.535 / 55.7 | element 3, asphere |
| 6 | 11.835 | 0.248 | air | asphere |
| 7 | 36.796 | 0.25 | 1.567 / 37.4 | element 4, asphere |
| 8 | 56.791 | 0.478 | air | asphere |
| 9 | 204.930 | 0.336 | 1.680 / 18.2 | element 5, asphere |
| 10 | 23.431 | 0.46 | air | asphere |
| 11 | 21.471 | 0.34 | 1.635 / 24.0 | element 6, asphere |
| 12 | 20.291 | 0.552 | air | asphere |
| 13 | 4.816 | 0.467 | 1.567 / 37.4 | element 7, asphere |
| 14 | 10.530 | 1.276 | air | asphere |
| 15 | 10.655 | 0.525 | 1.544 / 56.0 | element 8, asphere |
| 16 | 2.201 | 0.231 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.288 | 9.266E-03 | -4.772E-03 | 1.89E-02 | -4.189E-02 | 5.915E-02 | -5.666E-02 | 3.807E-02 | -1.823E-02 | 6.231E-03 | -1.503E-03 | 2.48E-04 | -2.639E-05 | 1.604E-06 | -4.107E-08 |
| 2 | 10.57 | 5.296E-03 | -1.532E-02 | 1.848E-02 | -1.988E-02 | 1.869E-02 | -1.933E-02 | 2.133E-02 | -1.869E-02 | 1.133E-02 | -4.608E-03 | 1.234E-03 | -2.088E-04 | 2.024E-05 | -8.56E-07 |
| 3 | -11.037 | 3.368E-03 | 1.487E-02 | -7.623E-02 | 1.975E-01 | -3.29E-01 | 3.747E-01 | -3.001E-01 | 1.717E-01 | -7.039E-02 | 2.053E-02 | -4.162E-03 | 5.583E-04 | -4.465E-05 | 1.618E-06 |
| 4 | -4.305 | -2.282E-03 | 1.331E-02 | -1.948E-02 | -5.069E-03 | 1.076E-01 | -2.644E-01 | 3.604E-01 | -3.191E-01 | 1.929E-01 | -8.054E-02 | 2.287E-02 | -4.222E-03 | 4.568E-04 | -2.199E-05 |
| 5 | 0.405 | -3.014E-03 | -4.251E-03 | 5.253E-02 | -2.155E-01 | 5.646E-01 | -9.771E-01 | 1.159E+00 | -9.649E-01 | 5.685E-01 | -2.36E-01 | 6.752E-02 | -1.267E-02 | 1.404E-03 | -6.962E-05 |
| 6 | -7.916 | -1.278E-02 | 2.758E-02 | -7.613E-02 | 1.219E-01 | -4.919E-02 | -1.831E-01 | 4.231E-01 | -4.757E-01 | 3.38E-01 | -1.607E-01 | 5.126E-02 | -1.055E-02 | 1.267E-03 | -6.752E-05 |
| 7 | 58.22 | -1.36E-02 | -6.621E-02 | 3.454E-01 | -1.069E+00 | 2.247E+00 | -3.327E+00 | 3.546E+00 | -2.753E+00 | 1.557E+00 | -6.348E-01 | 1.816E-01 | -3.461E-02 | 3.942E-03 | -2.03E-04 |
| 8 | 23.748 | -2.612E-02 | 6.579E-02 | -2.855E-01 | 8.597E-01 | -1.767E+00 | 2.582E+00 | -2.742E+00 | 2.14E+00 | -1.228E+00 | 5.125E-01 | -1.514E-01 | 3.003E-02 | -3.591E-03 | 1.958E-04 |
| 9 | -69.025 | -6.178E-02 | 2.122E-01 | -1.071E+00 | 3.521E+00 | -7.822E+00 | 1.212E+01 | -1.34E+01 | 1.07E+01 | -6.177E+00 | 2.553E+00 | -7.364E-01 | 1.407E-01 | -1.599E-02 | 8.187E-04 |
| 10 | 0.219 | -5.557E-02 | 1.125E-01 | -3.704E-01 | 8.331E-01 | -1.291E+00 | 1.406E+00 | -1.096E+00 | 6.174E-01 | -2.513E-01 | 7.306E-02 | -1.478E-02 | 1.972E-03 | -1.558E-04 | 5.511E-06 |
| 11 | -89.401 | -6.206E-02 | 6.254E-02 | -7.415E-02 | 5.546E-02 | -9.287E-03 | -3.47E-02 | 4.757E-02 | -3.398E-02 | 1.575E-02 | -4.976E-03 | 1.068E-03 | -1.495E-04 | 1.233E-05 | -4.536E-07 |
| 12 | -39.771 | -7.707E-02 | 5.434E-02 | -2.56E-02 | -1.515E-02 | 4.049E-02 | -3.909E-02 | 2.33E-02 | -9.434E-03 | 2.672E-03 | -5.297E-04 | 7.204E-05 | -6.398E-06 | 3.34E-07 | -7.772E-09 |
| 13 | 1.178 | -7.109E-02 | 3.19E-02 | -2.461E-02 | 1.376E-02 | -4.741E-03 | 4.823E-04 | 3.777E-04 | -2.165E-04 | 5.912E-05 | -9.983E-06 | 1.089E-06 | -7.51E-08 | 2.983E-09 | -5.216E-11 |
| 14 | 0.458 | -4.085E-02 | 1.083E-02 | -8.717E-04 | -5.097E-03 | 5.044E-03 | -2.661E-03 | 9.144E-04 | -2.167E-04 | 3.614E-05 | -4.234E-06 | 3.41E-07 | -1.797E-08 | 5.577E-10 | -7.719E-12 |
| 15 | 0.022 | -1.352E-01 | 5.645E-02 | -1.761E-02 | 4.068E-03 | -6.787E-04 | 8.232E-05 | -7.342E-06 | 4.841E-07 | -2.352E-08 | 8.303E-10 | -2.07E-11 | 3.449E-13 | -3.446E-15 | 1.56E-17 |
| 16 | -10.273 | -5.964E-02 | 2.059E-02 | -5.002E-03 | 8.245E-04 | -8.827E-05 | 5.412E-06 | -5.944E-08 | -2.138E-08 | 2.165E-09 | -1.132E-10 | 3.676E-12 | -7.447E-14 | 8.657E-16 | -4.419E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.41 | mm | 0.0296 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
