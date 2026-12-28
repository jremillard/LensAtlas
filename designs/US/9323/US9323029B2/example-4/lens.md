# Miniature camera lens, 6 elements, 5.16 mm, f/2.05

- lens: US9323029B2/example-4
- source: US9323029B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.16
- f_number: 2.05
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
5.16 mm at f/2.05, with a half field of 36.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16227 | air | stop |
| 2 | 2.38729 | 0.76432 | 1.54488 / 54.867 | element 1, asphere |
| 3 | -29.45298 | 0.07746 | air | asphere |
| 4 | 9.18262 | 0.33504 | 1.6335 / 23.618 | element 2, asphere |
| 5 | 3.10392 | 0.52092 | air | asphere |
| 6 | 9.3343 | 0.48308 | 1.54488 / 54.867 | element 3, asphere |
| 7 | 25.08432 | 0.42903 | air | asphere |
| 8 | -32.79328 | 0.40753 | 1.54488 / 54.867 | element 4, asphere |
| 9 | -2.27847 | 0.1096 | air | asphere |
| 10 | -1.38237 | 0.39383 | 1.6335 / 23.618 | element 5, asphere |
| 11 | -1.59905 | 0.60878 | air | asphere |
| 12 | 29.44261 | 0.79263 | 1.54488 / 54.867 | element 6, asphere |
| 13 | 1.83814 | 0.5193 | air | asphere |
| 14 | infinity | 0.27263 | 1.51633 / 64.141 |  |
| 15 | infinity | 0.47769 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3095166 | -9.3579369E-03 | -4.7344112E-02 | 3.338913E-01 | -1.2052413E+00 | 2.5503832E+00 | -3.1740075E+00 | 2.0048261E+00 |
| 3 | 8.0720329 | -9.3280903E-02 | 1.5953377E-01 | -1.2505416E+00 | 5.4336125E+00 | -1.0711246E+01 | 9.7773785E+00 | -7.9322445E-01 |
| 4 | -22.341937 | -1.9820245E-01 | 5.6784048E-01 | -2.0899291E+00 | 5.0149685E+00 | -3.4917952E+00 | -9.6099867E+00 | 2.7774158E+01 |
| 5 | -8.1610948 | -6.2708016E-02 | 5.0624337E-02 | 7.9894278E-02 | -5.1220691E-02 | 1.566882E-02 | -7.9836866E-02 | 5.9504761E-02 |
| 6 | 7.4260955 | -1.0845072E-01 | 1.604073E-01 | -1.9065838E-01 | -2.3659177E-01 | 9.2193203E-01 | -3.1816034E-01 | -2.0262492E+00 |
| 7 | -2042.4228 | -1.436357E-01 | 3.2383629E-01 | -4.3661578E-01 | -1.9097556E-01 | 1.5422709E+00 | -2.9279328E+00 | 3.7123935E+00 |
| 8 | 99 | -1.131072E-01 | 1.0149611E-01 | 1.322634E-01 | -9.2251949E-01 | 1.645711E+00 | -1.0993762E+00 | -4.6092974E-01 |
| 9 | 0.5164298 | -1.3448694E-01 | 3.4737196E-01 | 5.0015576E-01 | -2.3550564E+00 | 3.4797798E+00 | -2.7365384E+00 | 5.317668E-01 |
| 10 | -4.0157435 | -7.7997113E-02 | 4.4010686E-01 | -1.8536645E-01 | -3.9874046E-01 | 2.527472E-01 | -4.6849048E-02 | 1.6098861E-01 |
| 11 | -0.89990244 | 1.3912448E-01 | 7.0139525E-02 | -1.1808315E-01 | -3.0112619E-02 | 2.8258816E-02 | 2.5289271E-02 | -1.1201995E-02 |
| 12 | 9.689633 | -7.9897793E-02 | 1.6334613E-02 | 1.0152446E-02 | -5.3479348E-03 | -2.2813585E-05 | 9.8346132E-04 | -1.3006614E-04 |
| 13 | -6.8744527 | -5.8117228E-02 | 3.4823424E-02 | -8.6500946E-03 | 1.1459502E-04 | 4.1744488E-04 | -9.0000887E-05 | -1.0829071E-05 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 2 | -1.0934889E-01 | -6.8869315E-01 | 4.0553464E-01 | -7.5697228E-02 |
| 3 | -7.1155719E+00 | 6.9926102E+00 | -2.8866847E+00 | 4.6219992E-01 |
| 4 | -3.3535418E+01 | 2.2383588E+01 | -8.0735207E+00 | 1.2338056E+00 |
| 5 | 2.0520145E-02 | -3.0697005E-02 | 6.6014112E-03 | 4.6194701E-04 |
| 6 | 3.5853948E+00 | -2.6688879E+00 | 9.5572153E-01 | -1.3420223E-01 |
| 7 | -3.4267049E+00 | 2.1044367E+00 | -7.3855704E-01 | 1.0984399E-01 |
| 8 | 1.3389923E+00 | -9.75799E-01 | 3.2800162E-01 | -4.3676906E-02 |
| 9 | 1.2321314E+00 | -1.2534302E+00 | 4.8454885E-01 | -6.9056597E-02 |
| 10 | -8.9159209E-02 | -5.7915268E-02 | 5.3055925E-02 | -1.0420119E-02 |
| 11 | -6.1696497E-03 | 4.1773216E-03 | -7.5350634E-04 | 3.6646076E-05 |
| 12 | -4.5876312E-05 | -1.7849284E-05 | 1.1076779E-05 | -1.2102381E-06 |
| 13 | 1.0648595E-05 | -2.9653175E-06 | 4.192417E-07 | -2.4642477E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.16 | mm | 0.0206 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.18 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
