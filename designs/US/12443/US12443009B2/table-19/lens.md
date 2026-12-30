# Miniature camera lens, 8 elements, 7.24 mm

- lens: US12443009B2/table-19
- source: US12443009B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.24
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 16 aspheric surfaces. The focal length is 7.24 mm, with a half field
of 43.6 degrees.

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
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.572 | 0.784 | 1.544 / 56.0 | element 1, asphere |
| 2 | 6.812 | 0.025 | air | asphere |
| 3 | 5.290 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.535 | 0.188 | air | asphere |
| 5 | 5.385 | 0.516 | 1.535 / 55.7 | element 3, asphere |
| 6 | 11.583 | 0.267 | air | asphere |
| 7 | 76.309 | 0.25 | 1.567 / 37.4 | element 4, asphere |
| 8 | -1041.521 | 0.461 | air | asphere |
| 9 | 83.881 | 0.317 | 1.680 / 18.2 | element 5, asphere |
| 10 | 17.793 | 0.445 | air | asphere |
| 11 | 16.668 | 0.34 | 1.635 / 24.0 | element 6, asphere |
| 12 | 16.683 | 0.6 | air | asphere |
| 13 | 4.783 | 0.551 | 1.567 / 37.4 | element 7, asphere |
| 14 | 11.662 | 1.177 | air | asphere |
| 15 | 10.464 | 0.481 | 1.544 / 56.0 | element 8, asphere |
| 16 | 2.504 | 0.337 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.39 | 7.335E-03 | 5.061E-03 | -1.224E-02 | 2.714E-02 | -4.819E-02 | 6.113E-02 | -5.435E-02 | 3.414E-02 | -1.523E-02 | 4.803E-03 | -1.047E-03 | 1.501E-04 | -1.274E-05 | 4.85E-07 |
| 2 | 10.55 | -5.012E-03 | 1.771E-02 | -3.259E-02 | 7.002E-02 | -1.942E-01 | 3.513E-01 | -3.955E-01 | 2.935E-01 | -1.489E-01 | 5.214E-02 | -1.245E-02 | 1.938E-03 | -1.777E-04 | 7.288E-06 |
| 3 | -10.251 | -2.603E-03 | 3.239E-02 | -8.758E-02 | 2.231E-01 | -4.808E-01 | 7.204E-01 | -7.304E-01 | 5.11E-01 | -2.502E-01 | 8.572E-02 | -2.017E-02 | 3.111E-03 | -2.833E-04 | 1.156E-05 |
| 4 | -4.372 | -3.761E-03 | 3.364E-02 | -1.195E-01 | 3.332E-01 | -6.615E-01 | 9.098E-01 | -8.736E-01 | 5.922E-01 | -2.843E-01 | 9.575E-02 | -2.203E-02 | 3.283E-03 | -2.835E-04 | 1.066E-05 |
| 5 | 0.395 | -9.013E-03 | 3.613E-02 | -1.281E-01 | 3.204E-01 | -5.185E-01 | 5.478E-01 | -3.643E-01 | 1.279E-01 | 5.213E-03 | -2.949E-02 | 1.506E-02 | -3.91E-03 | 5.409E-04 | -3.173E-05 |
| 6 | -9.947 | -1.748E-02 | 8.713E-02 | -4.156E-01 | 1.254E+00 | -2.522E+00 | 3.553E+00 | -3.6E+00 | 2.656E+00 | -1.428E+00 | 5.533E-01 | -1.503E-01 | 2.713E-02 | -2.922E-03 | 1.42E-04 |
| 7 | -98.568 | -1.374E-02 | -6.288E-02 | 3.488E-01 | -1.15E+00 | 2.539E+00 | -3.906E+00 | 4.301E+00 | -3.436E+00 | 1.997E+00 | -8.365E-01 | 2.46E-01 | -4.822E-02 | 5.657E-03 | -3.003E-04 |
| 8 | 99 | -2.254E-02 | 5.776E-02 | -3.103E-01 | 1.049E+00 | -2.291E+00 | 3.439E+00 | -3.676E+00 | 2.851E+00 | -1.612E+00 | 6.6E-01 | -1.906E-01 | 3.691E-02 | -4.304E-03 | 2.287E-04 |
| 9 | 99 | -5.052E-02 | 7.639E-02 | -3.391E-01 | 1.116E+00 | -2.595E+00 | 4.27E+00 | -5.021E+00 | 4.248E+00 | -2.587E+00 | 1.122E+00 | -3.377E-01 | 6.702E-02 | -7.881E-03 | 4.158E-04 |
| 10 | 1.255 | -5.61E-02 | 1.068E-01 | -3.792E-01 | 9.31E-01 | -1.555E+00 | 1.805E+00 | -1.486E+00 | 8.775E-01 | -3.727E-01 | 1.127E-01 | -2.365E-02 | 3.269E-03 | -2.674E-04 | 9.789E-06 |
| 11 | -97.029 | -6.227E-02 | 5.049E-02 | -3.971E-02 | 2.39E-02 | -2.405E-02 | 3.493E-02 | -3.776E-02 | 2.674E-02 | -1.255E-02 | 3.946E-03 | -8.204E-04 | 1.079E-04 | -8.115E-06 | 2.645E-07 |
| 12 | -29.474 | -8.311E-02 | 6.226E-02 | -3.401E-02 | -9.904E-03 | 4.373E-02 | -4.832E-02 | 3.159E-02 | -1.375E-02 | 4.124E-03 | -8.562E-04 | 1.208E-04 | -1.106E-05 | 5.917E-07 | -1.405E-08 |
| 13 | 1.13 | -6.392E-02 | 1.147E-02 | 9.115E-03 | -2.166E-02 | 2.136E-02 | -1.32E-02 | 5.521E-03 | -1.607E-03 | 3.283E-04 | -4.674E-05 | 4.536E-06 | -2.856E-07 | 1.051E-08 | -1.717E-10 |
| 14 | -0.838 | -4.241E-02 | 1.72E-02 | -1.332E-02 | 8.466E-03 | -3.87E-03 | 1.218E-03 | -2.566E-04 | 3.434E-05 | -2.441E-06 | -6.507E-09 | 1.832E-08 | -1.66E-09 | 6.706E-11 | -1.078E-12 |
| 15 | -0.016 | -1.304E-01 | 5.537E-02 | -1.814E-02 | 4.358E-03 | -7.407E-04 | 9.004E-05 | -7.955E-06 | 5.158E-07 | -2.454E-08 | 8.463E-10 | -2.059E-11 | 3.349E-13 | -3.269E-15 | 1.447E-17 |
| 16 | -10.831 | -6.624E-02 | 2.741E-02 | -8.175E-03 | 1.732E-03 | -2.623E-04 | 2.866E-05 | -2.274E-06 | 1.31E-07 | -5.415E-09 | 1.566E-10 | -3.022E-12 | 3.543E-14 | -2.044E-16 | 2.552E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.24 | mm | 0.029 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
