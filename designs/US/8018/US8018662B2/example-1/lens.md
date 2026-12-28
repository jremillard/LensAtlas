# Miniature camera lens, 3 elements, 2.755 mm, f/2.85

- lens: US8018662B2/example-1
- source: US8018662B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.755
- f_number: 2.85
- half_field_deg: 32.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.755 mm at f/2.85, with a half field of 32.42 degrees.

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
- Half field: 32.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop in the patent, stop |
| 2 | 1.099 | 0.435 | 1.5247 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 8.682 | 0.4495 | air | 2 in the patent, asphere |
| 4 | -1.298 | 0.28 | 1.6142 / 26 | 3 in the patent, element 2, asphere |
| 5 | 38.578 | 0.2975 | air | 4 in the patent, asphere |
| 6 | 0.725 | 0.592 | 1.5247 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.161 | 0.5 | air | 6 in the patent, asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.2 | 7 in the patent |
| 9 | infinity | 0.438 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.06426815 | -1.27498E-01 | 6.576042E-01 | -5.443474E+00 | 1.378558E+01 | -1.817097E+01 | 0 | 0 |
| 3 | 0 | -4.730207E-01 | 2.729801E+00 | -2.311784E+01 | 8.432159E+01 | -1.630665E+02 | 1.246037E+02 | 0 |
| 4 | 0 | -1.875961E+00 | 9.379379E+00 | -4.552163E+01 | 1.617128E+02 | -3.228141E+02 | 2.782329E+02 | 0 |
| 5 | 0 | -2.729579E+00 | 1.217701E+01 | -3.960113E+01 | 8.828174E+01 | -1.066584E+02 | 5.491539E+01 | 0 |
| 6 | -4.497677 | -5.32388E-01 | 5.053916E-01 | -3.236248E-01 | 1.009636E-01 | -2.676717E-02 | 3.325881E-02 | -1.183349E-02 |
| 7 | -1.96154 | -4.587839E-01 | 2.802953E-01 | -5.856463E-02 | -8.315868E-02 | 6.737552E-02 | -1.961982E-02 | 1.919878E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.755 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
