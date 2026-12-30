# Camera lens, 4 elements, 2.75 mm, f/2.9

- lens: US7841785B2/example-18
- source: US7841785B2
- example: Example 18, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, portable
terminal, and method for manufacturing imaging lens". It has 4 elements and 4 aspheric surfaces. The
focal length is 2.75 mm at f/2.9.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 0.859 | 0.324 | 1.53 / 35 | element 1, asphere |
| 3 | infinity | 0.288 | 1.5168 / 61 |  |
| 4 | infinity | 0.036 | 1.5168 / 62 | element 2 |
| 5 | 1.165 | 0.383 | air | asphere |
| 6 | 3.935 | 0.115 | 1.53 / 35 | element 3, asphere |
| 7 | infinity | 0.288 | 1.5168 / 61 |  |
| 8 | infinity | 0.252 | 1.53 / 35 | element 4 |
| 9 | 22.176 | 0.425 | air | asphere |
| 10 | infinity | 0.432 | 1.5168 / 61 |  |
| 11 | infinity | 0.603 | air |  |
| 12 | infinity | -0.030059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.204 | 1.5E-02 | -5.92E-02 | 9.46E-01 | -8.99E-01 |
| 5 | -12.2 | 1.01E+00 | -8.08E-01 | -1.55E+00 | 1.44E+01 |
| 6 | -16.5 | -1E-01 | -3.43E-01 | -1.84E-01 | 5.97E-01 |
| 9 | -101000 | 6.95E-02 | -3.01E-01 | 1.94E-01 | -7.86E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
