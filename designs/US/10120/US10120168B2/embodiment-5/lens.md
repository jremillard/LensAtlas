# Camera lens, 4 elements, 10.911 mm, f/1.6

- lens: US10120168B2/embodiment-5
- source: US10120168B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.911
- f_number: 1.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 10.911 mm at
f/1.6, with a half field of 20 degrees.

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
- Half field: 20.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.343 | air | stop |
| 2 | 4.694993186 | 1.194 | 1.544 / 55.96 | element 1, asphere |
| 3 | 10.35463548 | 0.025 | air | asphere |
| 4 | 6.285292027 | 0.4 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.675922393 | 0.058 | air | asphere |
| 6 | 4.420467862 | 2.247 | 1.544 / 55.96 | element 3, asphere |
| 7 | -86.65974014 | 4.107 | air | asphere |
| 8 | -8.159088928 | 1.343 | 1.66 / 20.4 | element 4, asphere |
| 9 | 9.199210844 | 0.116 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.13 |  |
| 11 | infinity | 1.005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.33869 | 1.166582E-02 | -2.418735E-03 | 3.055429E-04 | -3.441749E-05 | 1.65497E-06 | -3.731149E-09 | -1.356047E-09 |
| 3 | 0 | 1.503183E-02 | -5.999387E-03 | 7.107695E-04 | -4.13542E-05 | 7.020296E-07 | 3.58072E-08 | -1.407835E-09 |
| 4 | 0 | 7.082855E-03 | -3.540396E-03 | 6.539935E-04 | -7.404378E-05 | 5.252761E-06 | -2.001017E-07 | 3.039063E-09 |
| 5 | 0 | -1.301872E-02 | 2.395922E-03 | -3.461682E-04 | 3.123056E-05 | -3.03369E-06 | 2.440528E-07 | -8.466106E-09 |
| 6 | 0 | -4.908348E-03 | 1.359669E-03 | -3.723532E-04 | 6.254493E-05 | -5.341744E-06 | 2.354392E-07 | -4.234854E-09 |
| 7 | 0 | 1.902303E-03 | 6.157765E-04 | -2.616993E-04 | 7.076076E-05 | -1.052788E-05 | 8.950113E-07 | -3.087408E-08 |
| 8 | 0 | -2.51552E-02 | 2.029833E-03 | 4.54044E-05 | -4.086961E-04 | 1.473443E-04 | -2.43186E-05 | 1.496527E-06 |
| 9 | -39.37373 | -1.937128E-02 | 2.740034E-03 | -4.045729E-04 | 2.404788E-05 | 8.489116E-07 | -1.907947E-07 | 7.252326E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.9109 | mm | 0.0436 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.648 | mm | 0.117 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.167 | mm | 0.113 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.774 | mm | 0.0622 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -14.2864), `f_element4` (calculated -6.35599):
  printed focal lengths are computed at the 555 nm reference wavelength; the V=20.4 index is a
  d-line value.
