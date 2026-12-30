# Miniature camera lens, 6 elements, 1.5 mm, f/1.98

- lens: US11733485B2/table-20
- source: US11733485B2
- example: Table 20, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.5
- f_number: 1.98
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 1.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.9 from surface 1.
- Stop: surface 7.
- F-number 1.98 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9003 | 0.2 | 1.55 / 45.0 | element 1, asphere |
| 2 | 0.9003 | 0.025 | air | asphere |
| 3 | 0.7029 | 0.15 | 1.60 / 29.4 | element 2, asphere |
| 4 | 0.4602 | 0.025 | air | asphere |
| 5 | 0.4330 | 0.2125 | 1.54 / 56.0 | element 3, asphere |
| 6 | -1.5858 | 0.025 | air | asphere |
| 7 | infinity | 0.3123 | air | stop |
| 8 | -0.3028 | 0.2005 | 1.67 / 20.0 | element 4, asphere |
| 9 | -0.4491 | 0.025 | air | asphere |
| 10 | -2.9630 | 0.2 | 1.54 / 56.0 | element 5, asphere |
| 11 | -12.8535 | 0.025 | air | asphere |
| 12 | 19.7700 | 0.239 | 1.56 / 37.8 | element 6, asphere |
| 13 | 4.6610 | 2.0869 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.7796 | -2.6996E-01 | 3.2046E+00 | -3.3346E+02 | 8.7554E+03 | -1.4769E+05 | 1.5196E+06 | -9.4282E+06 | 3.2314E+07 | -4.6853E+07 |
| 2 | 1.6533 | -1.1287E+01 | 1.0136E+01 | 9.1553E+02 | -9.2357E+03 | -2.1693E+03 | 7.0728E+05 | -6.058E+06 | 2.289E+07 | -3.446E+07 |
| 3 | -15.2614 | -5.5181E+00 | -6.3328E+01 | 1.1852E+03 | 1.7564E+04 | -7.0888E+05 | 9.643E+06 | -6.9998E+07 | 2.7147E+08 | -4.4416E+08 |
| 4 | -2.1981 | -1.5321E+00 | 2.8125E+00 | -1.3244E+03 | 9.084E+04 | -2.4471E+06 | 3.5994E+07 | -3.0618E+08 | 1.4236E+09 | -2.8234E+09 |
| 5 | -0.7255 | -1.4537E+00 | 7.113E+01 | -5.0177E+03 | 2.0665E+05 | -4.9486E+06 | 7.2022E+07 | -6.3301E+08 | 3.1056E+09 | -6.5828E+09 |
| 6 | 9.8317 | 6.6478E-01 | -4.3615E+01 | 3.0037E+03 | -1.156E+05 | 2.7161E+06 | -3.9734E+07 | 3.5191E+08 | -1.7259E+09 | 3.5679E+09 |
| 8 | -0.2158 | 6.7643E+00 | 3.0778E+01 | 5.5325E+02 | -7.0357E+04 | 2.7083E+06 | -5.521E+07 | 6.4203E+08 | -3.9854E+09 | 1.0228E+10 |
| 9 | -13.2647 | -2.5032E+01 | 7.4451E+02 | -1.6433E+04 | 2.6634E+05 | -3.0502E+06 | 2.3751E+07 | -1.1888E+08 | 3.4462E+08 | -4.3628E+08 |
| 10 | 50.658 | -1.7908E+01 | 4.3124E+02 | -8.6567E+03 | 1.2001E+05 | -1.1525E+06 | 7.5376E+06 | -3.3137E+07 | 9.2232E+07 | -1.1939E+08 |
| 11 | 99 | 4.6093E-01 | -6.7201E+01 | 1.1398E+03 | -9.8268E+03 | 5.1622E+04 | -1.7521E+05 | 3.7979E+05 | -4.7807E+05 | 2.6373E+05 |
| 12 | -99 | 2.5744E+00 | -8.5183E+01 | 1.1497E+03 | -8.8422E+03 | 4.2637E+04 | -1.3221E+05 | 2.5578E+05 | -2.799E+05 | 1.3178E+05 |
| 13 | 37.4004 | -1.4686E+00 | 7.9561E-01 | 1.0512E+01 | -3.6333E+01 | -3.6504E+01 | 5.1193E+02 | -1.4433E+03 | 1.8045E+03 | -8.4243E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.0163 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.489 mm) can differ a little from the printed one.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  none, 7, 8, 9, 10, 11, 12.
- The patent prints two F-numbers: 5.65 at the image for this near object, and 1.98 for an object at
  infinity. The second one is the focal length divided by the entrance pupil diameter and is used
  here.
