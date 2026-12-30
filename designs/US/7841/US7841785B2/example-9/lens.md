# Camera lens, 6 elements, 2.894 mm, f/2.8

- lens: US7841785B2/example-9
- source: US7841785B2
- example: Example 9, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.894
- f_number: 2.8
- half_field_deg: 31.82
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device, portable
terminal, and method for manufacturing imaging lens". It has 6 elements and 6 aspheric surfaces. The
focal length is 2.894 mm at f/2.8, with a half field of 31.82 degrees.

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
- Half field: 31.82 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.907 | 0.202 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.455 | 1.4874 / 70.44 | stop |
| 3 | infinity | 0.08 | 1.5071 / 54 | element 2 |
| 4 | 2.328 | 0.25 | air | asphere |
| 5 | -1.384 | 0.053 | 1.5071 / 54 | element 3, asphere |
| 6 | infinity | 0.3 | 1.4874 / 70.44 |  |
| 7 | infinity | 0.25 | 1.5071 / 54 | element 4 |
| 8 | -0.905 | 0.594 | air | asphere |
| 9 | -0.902 | 0.08 | 1.5071 / 54 | element 5, asphere |
| 10 | infinity | 0.3 | 1.4874 / 70.44 |  |
| 11 | infinity | 0.25 | 1.5071 / 54 | element 6 |
| 12 | -5.158 | 0.355 | air | asphere |
| 13 | infinity | 0.013296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.288 | -4.53E-02 | 2.12E-02 | -1.43E-01 |
| 4 | 2.82 | 1.22E-01 | 1.14E-01 | 3.05E-01 |
| 5 | 4.87 | -5.36E-02 | 2.6E-01 | 1.53E+00 |
| 8 | -0.00563 | 2.24E-01 | 1.77E-01 | 5.46E-01 |
| 9 | -1.4 | 2.14E-01 | 1.81E-03 | -1.27E-02 |
| 12 | -5.44 | -1.15E-02 | -1.07E-02 | 4.78E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.894 | mm | 0.0116 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints f = 2.874 mm, and that of example 8 prints 2.894 mm. The two numbers are
  exchanged: example 17 is the lens of example 9 with a shifted stop and prints 2.897 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
