# Miniature camera lens, 6 elements, 4.086 mm, f/2.04

- lens: US10025074B2/example-4
- source: US10025074B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.086
- f_number: 2.04
- half_field_deg: 42.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 4.086 mm at f/2.04, with a half field of
42.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.29 | air |  |
| 2 | infinity | -0.29 | air | stop |
| 3 | 1.7445 | 0.5931 | 1.543 / 56 | element 1, asphere |
| 4 | 10.9151 | 0.0301 | air | asphere |
| 5 | 6.8447 | 0.217 | 1.65 / 21.5 | element 2, asphere |
| 6 | 3.4284 | 0.3764 | air | asphere |
| 7 | -28.9748 | 0.4242 | 1.543 / 56 | element 3, asphere |
| 8 | -7.3877 | 0.1513 | air | asphere |
| 9 | -7.9 | 0.3096 | 1.635 / 23.9 | element 4, asphere |
| 10 | -100 | 0.375 | air | asphere |
| 11 | 15.9557 | 0.8963 | 1.534 / 55.64 | element 5, asphere |
| 12 | -2.4183 | 0.3457 | air | asphere |
| 13 | 2.9403 | 0.5 | 1.534 / 55.64 | element 6, asphere |
| 14 | 1.0306 | 0.6619 | air | asphere |
| 15 | infinity | 0.11 | 1.514 / 51.4 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.2815 | 0 | -3.93972E-03 | 0 | 5.18831E-03 | 0 | -1.53918E-02 | 0 |
| 4 | 10 | 0 | -4.13208E-02 | 0 | 2.97435E-02 | 0 | 1.01914E-02 | 0 |
| 5 | -10 | 0 | -4.42428E-02 | 0 | 5.96834E-02 | 0 | -3.17152E-02 | 0 |
| 6 | -20 | 0 | 4.56806E-02 | 0 | 1.12937E-01 | 0 | -6.48173E-01 | 0 |
| 7 | -10 | 0 | -3.89074E-02 | 0 | -5.01038E-02 | 0 | 1.25191E-02 | 0 |
| 8 | 10 | 0 | -5.95507E-02 | 0 | -3.37833E-02 | 0 | 6.18688E-02 | 0 |
| 9 | -10 | 1.25574E-02 | -1.10912E-01 | -2.24718E-01 | 3.15434E-01 | 4.63948E-02 | -1.48978E-01 | -7.99582E-02 |
| 10 | -10 | 4.86687E-02 | -2.2981E-01 | 6.59529E-02 | 4.35824E-02 | 1.77977E-02 | -2.29959E-02 | -3.98825E-03 |
| 11 | -2.921 | -1.42452E-02 | 5.05845E-02 | -1.24648E-01 | 2.41933E-02 | 2.94356E-02 | 3.59423E-03 | -1.12878E-02 |
| 12 | -10 | -6.74932E-02 | 8.23228E-03 | -1.66713E-03 | -2.64884E-02 | 1.00344E-02 | 1.14376E-02 | -1.29033E-03 |
| 13 | -0.2931 | -7.56212E-02 | -3.61372E-01 | 1.59178E-01 | 3.53172E-02 | -5.28136E-03 | -1.14312E-02 | 4.75087E-04 |
| 14 | -4.7423 | 8.18211E-03 | -1.89708E-01 | 1.05292E-01 | 2.7091E-02 | -3.83388E-02 | 8.44105E-03 | 2.07354E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 3.63792E-03 | 0 | 8.95899E-03 | 0 | -9.9283E-03 | 0 | 0 |
| 4 | -3.31381E-02 | 0 | 1.21655E-02 | 0 | -5.9624E-03 | 0 | 0 |
| 5 | 8.88178E-02 | 0 | -1.41545E-01 | 0 | 1.01735E-01 | 0 | -2.90403E-02 |
| 6 | 1.85621E+00 | 0 | -2.73398E+00 | 0 | 2.05419E+00 | 0 | -6.13763E-01 |
| 7 | 2.65621E-02 | 0 | -1.11968E-01 | 0 | 7.88884E-02 | 0 | -5.66499E-03 |
| 8 | -1.38505E-01 | 0 | 7.11882E-02 | 0 | 9.70643E-03 | 0 | -1.00559E-02 |
| 9 | 1.49993E-02 | 4.73794E-02 | 1.09072E-02 | 4.39912E-03 | 2.36198E-03 | -1.42414E-02 | -8.51146E-03 |
| 10 | -1.00955E-02 | 2.62381E-03 | 6.54043E-04 | 1.22115E-03 | 4.15713E-03 | 1.45367E-03 | -4.90237E-04 |
| 11 | -2.53888E-03 | 3.00579E-03 | -2.30299E-03 | 1.61899E-03 | -1.19329E-03 | 6.2888E-04 | 2.66816E-04 |
| 12 | -2.43307E-03 | -4.50935E-04 | -8.54151E-05 | 3.31411E-04 | 7.14638E-05 | -5.82558E-05 | -4.45364E-06 |
| 13 | 1.29255E-03 | 2.44622E-05 | -1.10886E-04 | 1.69055E-06 | 5.46937E-06 | -6.54776E-07 | 1.16059E-08 |
| 14 | 2.21843E-04 | 4.9832E-05 | -1.19202E-04 | -2.81032E-06 | 1.23497E-05 | -3.4621E-07 | -3.76497E-07 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 7.88757E-03 | 1.03412E-02 | 4.98954E-03 | -1.03297E-02 |
| 10 | -1.21392E-03 | -8.96049E-04 | -2.48164E-05 | 3.98869E-04 |
| 11 | -5.1253E-05 | -1.5857E-04 | -1.84661E-05 | 3.57206E-05 |
| 12 | 7.78191E-07 | 8.27316E-07 | -8.16602E-08 | 1.2193E-08 |
| 13 | 8.68455E-10 | -1.40418E-09 | -1.92416E-10 | 9.35782E-11 |
| 14 | -4.09257E-09 | 6.54674E-11 | 3.8465E-10 | 2.1406E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.086 | mm | 0.0163 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -10.832 | mm | 0.0867 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | -13.527 | mm | 0.108 | printed | lens table of Example 4 in text.md |
| f_element6 | focal length of element 6 in air |  | -3.269 | mm | 0.0262 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
