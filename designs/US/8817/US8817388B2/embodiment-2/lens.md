# Miniature camera lens, 4 elements, 3.252 mm, f/2.552

- lens: US8817388B2/embodiment-2
- source: US8817388B2
- example: Embodiment 2 (Tables 4 and 6), in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.252
- f_number: 2.552
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging device". It has 4
elements and 6 aspheric surfaces. The focal length is 3.252 mm at f/2.552.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0515 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.159 | 0.509 | 1.544 / 56.1 | element 1, asphere |
| 2 | -16.447 | 0.103 | air | asphere |
| 3 | -7.686 | 0.26 | 1.635 / 24 | element 2, asphere |
| 4 | 2.963 | 0.564 | air | asphere |
| 5 | -1.955 | 0.731 | 1.544 / 56.1 | element 3, asphere |
| 6 | -0.701 | 0.151 | air | asphere |
| 7 | -3.911 | 0.391 | 1.531 / 55.8 | element 4, asphere |
| 8 | 1.128 | 0.547 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.3 | air |  |
| 11 | infinity | -0.00618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.139384 | 6.41428E-03 | 2.18943E-01 | -9.52083E-01 | 2.21967E+00 | -1.86435E+00 | 0 |
| 2 | 96.3703 | 2.0992E-01 | -3.84463E-01 | 9.34466E-01 | -2.48837E+00 | 2.03905E+00 | 0 |
| 3 | -626.914 | 2.47631E-01 | -2.75693E-01 | -4.31773E-01 | -4.45491E-01 | 4.65867E+00 | -8.01806E+00 |
| 4 | 8.96736 | 3.30417E-01 | -2.57023E-01 | -1.15051E+00 | 4.99831E+00 | -7.40833E+00 | 4.07362E+00 |
| 5 | 4.01032 | -5.85947E-02 | 5.82921E-02 | -4.94994E-01 | 1.21756E+00 | -8.80821E-01 | 0 |
| 6 | -4.02607 | -4.96367E-01 | 7.75462E-01 | -1.08628E+00 | 8.79966E-01 | -2.71666E-01 | 0 |
| 7 | -104.158 | -2.44118E-01 | 2.18004E-01 | -8.20733E-02 | 1.54752E-02 | -1.26804E-03 | 6.81234E-06 |
| 8 | -11.2046 | -1.73447E-01 | 1.01047E-01 | -4.48157E-02 | 1.07604E-02 | -1.01832E-03 | -1.75951E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.252 | mm | 0.013 | printed | lens table of Table 4 in text.md |
| total_length | surface 1 to the image |  | 3.855 | mm | 0.01 | printed | Table 2 in text.md: OL |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the "effective diagonal length" of the image sensor as 2.268 mm. That fits half the
  diagonal (half field about 35 degrees); the field itself is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
