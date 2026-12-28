# Miniature camera lens, 3 elements, 2.191 mm, f/2.2

- lens: US11209619B2/embodiment-4
- source: US11209619B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.191
- f_number: 2.2
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optrics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.191 mm at f/2.2, with a half field of
39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air | stop in the patent, stop |
| 2 | 1.293 | 0.464 | 1.5446 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 108.454 | 0.305 | air | 2 in the patent, asphere |
| 4 | -0.913 | 0.158 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | -1.121 | 0.435 | air | 4 in the patent, asphere |
| 6 | 1.039 | 0.519 | 1.5352 / 56.12 | 5 in the patent, element 3, asphere |
| 7 | 1.149 | 0.575 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.176 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -20.304 | 1.2839E+00 | -1.2545E+01 | 1.1071E+02 | -6.2417E+02 | 1.9677E+03 | -3.2447E+03 | 2.2371E+03 |
| 3 | -995.36 | -1.1468E+00 | 1.273E+01 | -1.5264E+02 | 1.1778E+03 | -5.3828E+03 | 1.2672E+04 | -1.1223E+04 |
| 4 | 0.66734 | -2.4032E+00 | 2.6818E+01 | -2.4804E+02 | 1.799E+03 | -7.2938E+03 | 1.5786E+04 | -1.4817E+04 |
| 5 | 0.28559 | -1.1299E+00 | 2.5647E+00 | 2.3713E+01 | -1.4198E+02 | 5.602E+02 | -1.1627E+03 | 8.6455E+02 |
| 6 | -4.8153 | -2.7754E-01 | -5.523E-02 | 3.9195E-01 | -3.1926E-01 | 1.0108E-01 | -9.0955E-03 | -7.5401E-04 |
| 7 | -0.86872 | -4.1545E-01 | 6.1278E-02 | 2.107E-01 | -2.7059E-01 | 1.5752E-01 | -4.5628E-02 | 5.187E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.191 | mm | 0.00876 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.5 deg | 1.851 | mm | 0.037 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
