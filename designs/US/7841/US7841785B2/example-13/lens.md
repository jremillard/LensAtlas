# Camera lens, 4 elements, 3.03 mm, f/3.5

- lens: US7841785B2/example-13
- source: US7841785B2
- example: Example 13, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.998
- f_number: 3.5
- half_field_deg: 30.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, portable
terminal, and method for manufacturing imaging lens". It has 4 elements and 4 aspheric surfaces. The
focal length is 2.998 mm at f/3.5, with a half field of 30.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.78 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.865 | 0.269 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.152 | 1.4874 / 70.44 |  |
| 3 | infinity | 0.213 | 1.4996 / 62.2 | stop |
| 4 | infinity | 0.138 | 1.5071 / 54 | element 2 |
| 5 | 1.337 | 0.591 | air | asphere |
| 6 | 14.221 | 0.066 | 1.5071 / 54 | element 3, asphere |
| 7 | infinity | 0.499 | 1.595 / 35.53 |  |
| 8 | infinity | 0.371 | 1.5071 / 54 | element 4 |
| 9 | 18.481 | 0.899 | air | asphere |
| 10 | infinity | 0.019082 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.00363 | 6.26E-03 | -1.04E-01 | 5.62E-01 | 3.93E-01 | -9.48E+00 | 2.1E+01 |
| 5 | 3.01 | 1.77E-01 | 2.15E-01 | 6.22E-01 | 1.07E+00 | -6.8E+00 | -6.54E-01 |
| 6 | -118 | -2.02E-01 | 1.6E-02 | -2.2E-02 | -7.63E-02 | -1.35E-02 | 2.06E-01 |
| 9 | 99.4 | -6.2E-02 | -5.65E-02 | 1.45E-02 | 2.53E-04 | -4.64E-03 | -2.95E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.998 | mm | 0.0304 | printed | table 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives 3.020 mm, 0.7 % more than the printed 2.998 mm. The rays focus; the reason is not
  known.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
