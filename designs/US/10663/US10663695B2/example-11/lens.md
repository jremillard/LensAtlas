# Miniature camera lens, 5 elements, 3.36 mm, f/1.9

- lens: US10663695B2/example-11
- source: US10663695B2
- example: Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 1.9
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
12 aspheric surfaces. The focal length is 3.36 mm at f/1.9, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3792 | air | stop |
| 2 | 1.2242 | 0.5914 | 1.497 / 81.55 | element 1, asphere |
| 3 | 3.2654 | 0.1744 | air | asphere |
| 4 | 4.5104 | 0.22 | 1.65 / 21.54 | element 2, asphere |
| 5 | 3.2913 | 0.2377 | air | asphere |
| 6 | 11.4566 | 0.3561 | 1.535 / 55.66 | element 3, asphere |
| 7 | -20.5659 | 0.2138 | air | asphere |
| 8 | -1.8909 | 0.35 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.994 | 0.02 | air | asphere |
| 10 | infinity | 0.275 | 1.65 / 21.54 | asphere |
| 11 | infinity | 0.1382 | air | asphere |
| 12 | -8.9115 | 0.45 | 1.535 / 55.66 | element 5, asphere |
| 13 | 1.4807 | 0.1508 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6172 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.853323E-03 | 9.72283E-03 | -1.741557E-02 | 7.896126E-02 | -8.265374E-02 | 4.084531E-02 | 0 |
| 3 | 0 | -6.542153E-02 | 1.115535E-01 | -4.093871E-01 | 9.059203E-01 | -1.047643E+00 | 4.400629E-01 | 0 |
| 4 | 0 | -2.346937E-01 | 4.000772E-01 | -1.425189E+00 | 3.460904E+00 | -4.179792E+00 | 1.919045E+00 | 0 |
| 5 | 0 | -1.445645E-01 | 1.88526E-01 | -5.925904E-01 | 2.526849E+00 | -4.030044E+00 | 2.493209E+00 | 0 |
| 6 | 0 | -1.056966E-01 | -3.779418E-01 | 1.20438E+00 | -2.751107E+00 | 3.544737E+00 | -1.713108E+00 | 0 |
| 7 | 0 | -9.367614E-02 | 1.686798E-01 | -8.543157E-01 | 1.24495E+00 | -1.452755E+00 | 1.389702E+00 | -5.285055E-01 |
| 8 | 0 | -2.908666E-03 | 1.042669E+00 | -2.1363E+00 | 1.771914E+00 | -6.770531E-01 | 1.077886E-01 | -4.022856E-03 |
| 9 | -3 | 6.878398E-02 | 1.825134E-01 | -1.721635E-01 | -7.70291E-03 | 6.895284E-02 | -3.043831E-02 | 3.995977E-03 |
| 10 | 0 | 2.449628E-01 | -5.556753E-01 | 3.287377E-01 | -9.215944E-02 | 3.137494E-02 | -1.227632E-02 | 1.864776E-03 |
| 11 | 0 | 2.164858E-01 | -4.458299E-01 | 2.712478E-01 | -7.211561E-02 | 7.372614E-03 | 1.476141E-04 | -5.108027E-05 |
| 12 | 0 | -9.559675E-02 | -3.573676E-02 | 8.617697E-02 | -4.258342E-02 | 9.839882E-03 | -1.116036E-03 | 4.985992E-05 |
| 13 | -11 | -1.230986E-01 | 5.582625E-02 | -1.146591E-02 | -1.115224E-03 | 8.189923E-04 | -1.158143E-04 | 5.325158E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.4 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
