# Camera lens, 6 elements, 0.9 mm, f/2

- lens: US11391925B2/table-5
- source: US11391925B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Young Optics Inc. from the patent "Optical lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 0.9 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.319 | 1 | 1.804 / 46.5 | element 1 |
| 2 | 3.105 | 1.543 | air |  |
| 3 | 4.378 | 0.484 | 1.536 / 56 | element 2 |
| 4 | 0.872 | 1.651 | air |  |
| 5 | 3.171 | 1.301 | 1.64 / 23.5 | element 3 |
| 6 | -41 | 0.358 | air | stop |
| 7 | infinity | 0.09 | air |  |
| 8 | 26.147 | 1.278 | 1.804 / 39.6 | element 4 |
| 9 | -2.96 | 0.181 | air |  |
| 10 | 3.357 | 0.364 | 1.64 / 23.5 | element 5, asphere |
| 11 | 0.678 | 0 | air |  |
| 12 | 0.678 | 2.757 | 1.536 / 56 | element 6, asphere |
| 13 | -2.164 | 0.11 | air | asphere |
| 14 | infinity | 0.33 | 1.517 / 64.2 |  |
| 15 | infinity | 0.364 | air |  |
| 16 | infinity | 0.44 | 1.517 / 64.2 |  |
| 17 | infinity | 0.05 | air |  |
| 18 | infinity | 0.010422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 0 | -3.4E-02 | 9.06E-03 | 1.52E-03 | 3.43E-03 | -1.16E-03 | -4.71E-03 |
| 12 | 0 | 2.5E-02 | 5.51E-02 | -5.04E-05 | 2.86E-03 | 2.04E-04 | -5.22E-03 |
| 13 | 0 | 1.75E-03 | 1.13E-03 | -2.17E-03 | 3.7E-04 | -3.77E-06 | -3.92E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
