# Miniature camera lens, 7 elements, 6.281 mm

- lens: US12510733B2/table-1
- source: US12510733B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.281
- half_field_deg: 42.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.281 mm, with a half field
of 42.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.301 | 0.951 | 1.544 / 56.1 | element 1, asphere |
| 2 | 8.456 | 0.117 | air | asphere |
| 3 | 11.447 | 0.23 | 1.680 / 18.4 | element 2, asphere |
| 4 | 5.666 | 0.343 | air | asphere |
| 5 | 26.528 | 0.354 | 1.544 / 56.1 | element 3, asphere |
| 6 | -40.455 | 0.242 | air | asphere |
| 7 | -42.676 | 0.341 | 1.680 / 18.4 | element 4, asphere |
| 8 | 58.663 | 0.45 | air | asphere |
| 9 | 80.957 | 0.3 | 1.614 / 25.9 | element 5, asphere |
| 10 | 20.858 | 0.498 | air | asphere |
| 11 | 4.765 | 0.723 | 1.567 / 38.0 | element 6, asphere |
| 12 | 61.184 | 1.02 | air | asphere |
| 13 | 7.174 | 0.45 | 1.535 / 56.1 | element 7, asphere |
| 14 | 2.047 | 0.246 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 | filter or cover glass |
| 16 | infinity | 0.695 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.409307 | -8.31E-04 | -1.0954E-02 | 1.73544E-01 | -6.59641E-01 | 1.402625E+00 | -1.934881E+00 | 1.840203E+00 | -1.241158E+00 | 5.99314E-01 | -2.05956E-01 | 4.9199E-02 | -7.766E-03 | 7.28E-04 | -3.1E-05 |
| 2 | 10.056847 | -2.1251E-02 | 1.62071E-01 | -7.49349E-01 | 2.137579E+00 | -4.054826E+00 | 5.370736E+00 | -5.10571E+00 | 3.529421E+00 | -1.776401E+00 | 6.44008E-01 | -1.63764E-01 | 2.7714E-02 | -2.803E-03 | 1.28E-04 |
| 3 | 45.312979 | 1.3934E-02 | -1.54016E-01 | 7.90108E-01 | -2.595595E+00 | 5.860244E+00 | -9.340511E+00 | 1.0692531E+01 | -8.872295E+00 | 5.337356E+00 | -2.302705E+00 | 6.93938E-01 | -1.38619E-01 | 1.6485E-02 | -8.83E-04 |
| 4 | 2.487952 | 3.484E-03 | 2.375E-03 | -1.32911E-01 | 8.95481E-01 | -3.084035E+00 | 6.849797E+00 | -1.058036E+01 | 1.1690369E+01 | -9.292762E+00 | 5.26234E+00 | -2.067075E+00 | 5.34197E-01 | -8.153E-02 | 5.557E-03 |
| 5 | 0 | -5.4362E-02 | 4.52113E-01 | -2.965686E+00 | 1.2544847E+01 | -3.5948148E+01 | 7.2123774E+01 | -1.034362E+02 | 1.07173166E+02 | -8.0289232E+01 | 4.3032344E+01 | -1.6074248E+01 | 3.971735E+00 | -5.83065E-01 | 3.8482E-02 |
| 6 | -99 | 5.644E-03 | -2.80279E-01 | 1.718362E+00 | -6.740773E+00 | 1.805317E+01 | -3.419915E+01 | 4.6828916E+01 | -4.686642E+01 | 3.4318505E+01 | -1.819666E+01 | 6.805614E+00 | -1.703605E+00 | 2.56271E-01 | -1.7522E-02 |
| 7 | 0 | -4.0486E-02 | 9.876E-02 | -1.349501E+00 | 7.785785E+00 | -2.624257E+01 | 5.7747088E+01 | -8.757875E+01 | 9.4047699E+01 | -7.219316E+01 | 3.9387875E+01 | -1.492106E+01 | 3.731181E+00 | -5.53753E-01 | 3.6932E-02 |
| 8 | 0 | -5.0269E-02 | 4.912E-02 | -6.8509E-02 | -1.0117E-02 | 2.20145E-01 | -4.4127E-01 | 4.9358E-01 | -3.56182E-01 | 1.70157E-01 | -5.2262E-02 | 9.247E-03 | -5.87E-04 | -7E-05 | 1E-05 |
| 9 | 0 | -8.0653E-02 | 6.428E-03 | 2.3844E-01 | -7.96071E-01 | 1.493697E+00 | -1.861546E+00 | 1.621474E+00 | -1.009019E+00 | 4.51097E-01 | -1.4363E-01 | 3.174E-02 | -4.618E-03 | 3.97E-04 | -1.5E-05 |
| 10 | -34.86867 | -1.0805E-01 | 6.4336E-02 | -2.1088E-02 | -3.4191E-02 | 7.4322E-02 | -7.5697E-02 | 4.9215E-02 | -2.1917E-02 | 6.838E-03 | -1.493E-03 | 2.24E-04 | -2.2E-05 | 1E-06 | 0 |
| 11 | -17.664 | -2.3087E-02 | 5.508E-03 | -4.831E-03 | 1E-04 | 2.269E-03 | -1.822E-03 | 7.73E-04 | -2.09E-04 | 3.8E-05 | -5E-06 | 0 | 0 | 0 | 0 |
| 12 | 93.965924 | -5.692E-03 | 4.115E-03 | -7.554E-03 | 5.09E-03 | -2.315E-03 | 8.02E-04 | -2.18E-04 | 4.6E-05 | -7E-06 | 1E-06 | 0 | 0 | 0 | 0 |
| 13 | 1.137637 | -1.50559E-01 | 6.7595E-02 | -2.5527E-02 | 7.578E-03 | -1.66E-03 | 2.67E-04 | -3.2E-05 | 3E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -7.792588 | -7.3145E-02 | 3.2589E-02 | -1.1959E-02 | 3.314E-03 | -6.84E-04 | 1.06E-04 | -1.2E-05 | 1E-06 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.281 | mm | 0.0251 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
