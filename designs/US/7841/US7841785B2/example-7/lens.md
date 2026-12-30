# Camera lens, 5 elements, 2.927 mm, f/2.8

- lens: US7841785B2/example-7
- source: US7841785B2
- example: Example 7, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.927
- f_number: 2.8
- half_field_deg: 30.88
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, portable
terminal, and method for manufacturing imaging lens". It has 5 elements and 5 aspheric surfaces. The
focal length is 2.927 mm at f/2.8, with a half field of 30.88 degrees.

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
- Half field: 30.88 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.798 | 0.339 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.308 | 1.5508 / 43.35 | stop |
| 3 | infinity | 0.109 | 1.5737 / 29 | element 2 |
| 4 | 2.618 | 0.207 | air | asphere |
| 5 | -1.816 | 0.099 | 1.5737 / 29 | element 3, asphere |
| 6 | infinity | 0.375 | 1.5508 / 43.35 |  |
| 7 | infinity | 0.1 | air |  |
| 8 | 3.325 | 0.104 | 1.5071 / 54 | element 4, asphere |
| 9 | infinity | 0.304 | 1.5531 / 43.28 |  |
| 10 | infinity | 0.572 | 1.5071 / 54 | element 5 |
| 11 | 3.856 | 0.658 | air | asphere |
| 12 | infinity | 0.006154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0195 | -7.5E-04 | 1.22E-01 | -1.64E-01 | 8.9E-01 | -2.19E+00 | 4.9E+00 | 0 |
| 4 | 24.3 | 1.22E-01 | -4.91E-01 | 1.15E+00 | 2.3E-02 | -8.87E+00 | -3.57E+00 | -1.85E+02 |
| 5 | 10.9 | 2.12E-01 | -1.32E+00 | 1.69E+00 | -3.12E+00 | 2.7E+00 | 2.82E+01 | 4.19E+01 |
| 8 | -136 | -1.18E-01 | -4.71E-02 | 1E-03 | -3.52E-02 | -6.31E-03 | -2.61E-04 | 1.4E-02 |
| 11 | -106 | -1.22E-01 | 1.34E-02 | -1.88E-02 | -1.51E-02 | 7.97E-03 | 4.14E-03 | -3.86E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 4 | 8.43E+02 | 0 |
| 5 | -1.28E+03 | 5.02E+00 |
| 8 | 3.75E-02 | 2.89E-02 |
| 11 | 2.95E-04 | 7.25E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.927 | mm | 0.0117 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
