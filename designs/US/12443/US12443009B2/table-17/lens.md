# Miniature camera lens, 8 elements, 7.24 mm

- lens: US12443009B2/table-17
- source: US12443009B2
- example: Table 17, TABLE-US-00017 in text.md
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
| 1 | 2.574 | 0.79 | 1.544 / 56.0 | element 1, asphere |
| 2 | 6.851 | 0.025 | air | asphere |
| 3 | 5.666 | 0.22 | 1.680 / 18.2 | element 2, asphere |
| 4 | 3.714 | 0.178 | air | asphere |
| 5 | 5.493 | 0.51 | 1.535 / 55.7 | element 3, asphere |
| 6 | 11.862 | 0.277 | air | asphere |
| 7 | 249.628 | 0.253 | 1.567 / 37.4 | element 4, asphere |
| 8 | -82.455 | 0.469 | air | asphere |
| 9 | 68.058 | 0.305 | 1.680 / 18.2 | element 5, asphere |
| 10 | 16.384 | 0.44 | air | asphere |
| 11 | 17.841 | 0.34 | 1.635 / 24.0 | element 6, asphere |
| 12 | 17.630 | 0.614 | air | asphere |
| 13 | 4.769 | 0.549 | 1.567 / 37.4 | element 7, asphere |
| 14 | 12.115 | 1.216 | air | asphere |
| 15 | 10.670 | 0.45 | 1.544 / 56.0 | element 8, asphere |
| 16 | 2.500 | 0.272 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 18 | infinity | 0.822 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.409 | 4.785E-03 | 1.987E-02 | -6.572E-02 | 1.48E-01 | -2.299E-01 | 2.502E-01 | -1.937E-01 | 1.079E-01 | -4.33E-02 | 1.241E-02 | -2.478E-03 | 3.276E-04 | -2.577E-05 | 9.134E-07 |
| 2 | 10.628 | 1.137E-03 | -1.686E-02 | 7.589E-02 | -2.068E-01 | 3.495E-01 | -4.149E-01 | 3.666E-01 | -2.435E-01 | 1.201E-01 | -4.296E-02 | 1.077E-02 | -1.786E-03 | 1.756E-04 | -7.742E-06 |
| 3 | -10.223 | -4.263E-04 | 2.781E-02 | -9.975E-02 | 2.694E-01 | -5.189E-01 | 6.759E-01 | -5.995E-01 | 3.687E-01 | -1.586E-01 | 4.746E-02 | -9.635E-03 | 1.257E-03 | -9.397E-05 | 3.003E-06 |
| 4 | -4.31 | -5.237E-03 | 4.74E-02 | -1.78E-01 | 4.786E-01 | -8.836E-01 | 1.126E+00 | -1.005E+00 | 6.379E-01 | -2.883E-01 | 9.192E-02 | -2.014E-02 | 2.873E-03 | -2.388E-04 | 8.694E-06 |
| 5 | 0.269 | -1.003E-02 | 3.698E-02 | -1.336E-01 | 3.556E-01 | -6.276E-01 | 7.4E-01 | -5.795E-01 | 2.904E-01 | -8.013E-02 | 1.976E-03 | 7.022E-03 | -2.548E-03 | 4.025E-04 | -2.532E-05 |
| 6 | -6.764 | -1.56E-02 | 8.897E-02 | -4.343E-01 | 1.251E+00 | -2.329E+00 | 2.986E+00 | -2.727E+00 | 1.808E+00 | -8.752E-01 | 3.071E-01 | -7.634E-02 | 1.279E-02 | -1.3E-03 | 6.078E-05 |
| 7 | -99 | -1.226E-02 | -5.725E-02 | 3.047E-01 | -9.669E-01 | 2.052E+00 | -3.025E+00 | 3.181E+00 | -2.421E+00 | 1.337E+00 | -5.306E-01 | 1.475E-01 | -2.73E-02 | 3.018E-03 | -1.51E-04 |
| 8 | 99 | -2.778E-02 | 1.251E-01 | -6.939E-01 | 2.372E+00 | -5.292E+00 | 8.151E+00 | -8.947E+00 | 7.114E+00 | -4.113E+00 | 1.713E+00 | -5.006E-01 | 9.749E-02 | -1.136E-02 | 5.997E-04 |
| 9 | -9.12 | -4.552E-02 | 4.112E-02 | -1.818E-01 | 6.655E-01 | -1.712E+00 | 3.031E+00 | -3.745E+00 | 3.272E+00 | -2.032E+00 | 8.907E-01 | -2.693E-01 | 5.345E-02 | -6.263E-03 | 3.285E-04 |
| 10 | -8.89 | -5.969E-02 | 1.273E-01 | -4.419E-01 | 1.06E+00 | -1.741E+00 | 1.998E+00 | -1.631E+00 | 9.58E-01 | -4.053E-01 | 1.222E-01 | -2.56E-02 | 3.535E-03 | -2.889E-04 | 1.057E-05 |
| 11 | -99 | -6.151E-02 | 2.919E-02 | 4.086E-02 | -1.524E-01 | 2.314E-01 | -2.211E-01 | 1.444E-01 | -6.641E-02 | 2.176E-02 | -5.069E-03 | 8.259E-04 | -9.036E-05 | 6.037E-06 | -1.882E-07 |
| 12 | -25.258 | -8.588E-02 | 6.123E-02 | -2.208E-02 | -3.612E-02 | 7.624E-02 | -7.431E-02 | 4.571E-02 | -1.909E-02 | 5.546E-03 | -1.121E-03 | 1.545E-04 | -1.386E-05 | 7.28E-07 | -1.701E-08 |
| 13 | 1.124 | -6.004E-02 | 6.548E-03 | 1.787E-02 | -3.157E-02 | 2.853E-02 | -1.672E-02 | 6.722E-03 | -1.893E-03 | 3.754E-04 | -5.204E-05 | 4.927E-06 | -3.032E-07 | 1.093E-08 | -1.75E-10 |
| 14 | -1.114 | -3.723E-02 | 1.165E-02 | -4.492E-03 | -3.394E-04 | 1.654E-03 | -1.12E-03 | 4.344E-04 | -1.103E-04 | 1.904E-05 | -2.251E-06 | 1.794E-07 | -9.212E-09 | 2.752E-10 | -3.635E-12 |
| 15 | -0.028 | -1.412E-01 | 6.995E-02 | -2.601E-02 | 6.729E-03 | -1.195E-03 | 1.493E-04 | -1.341E-05 | 8.765E-07 | -4.18E-08 | 1.44E-09 | -3.487E-11 | 5.636E-13 | -5.459E-15 | 2.396E-17 |
| 16 | -9.532 | -8.214E-02 | 4.074E-02 | -1.361E-02 | 3.052E-03 | -4.718E-04 | 5.151E-05 | -4.028E-06 | 2.264E-07 | -9.054E-09 | 2.512E-10 | -4.594E-12 | 4.979E-14 | -2.438E-16 | 2.995E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.24 | mm | 0.029 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
