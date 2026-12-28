# Miniature camera lens, 4 elements, 4.256 mm, f/3.2

- lens: US7764442B2/example-1
- source: US7764442B2
- example: Practical Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.256
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Komatsulite Mfg. Co., Ltd. from the patent "Image taking lens". It has 4
elements and 8 aspheric surfaces. The focal length is 4.256 mm at f/3.2.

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
| 1 | infinity | 0.01 | air | stop in the patent, stop |
| 2 | 2.17 | 0.748 | 1.5331 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -7.337 | 0.04 | air | 2 in the patent, asphere |
| 4 | 7.055 | 0.369 | 1.6142 / 25.4 | 3 in the patent, element 2, asphere |
| 5 | 2.008 | 0.958 | air | 4 in the patent, asphere |
| 6 | -4.212 | 0.689 | 1.5331 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -1.025 | 0.044 | air | 6 in the patent, asphere |
| 8 | 2.427 | 0.43 | 1.5331 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.859 | 0.6 | air | 8 in the patent, asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.984923 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.7666 | -2.83E-03 | -8.262E-03 | 1.206E-02 | -2.814E-02 | 0 |
| 3 | 38.28 | -7.022E-03 | -1.661E-02 | 2.209E-02 | -1.118E-03 | 0 |
| 4 | 7.428 | -5.36E-02 | -1.603E-02 | 5.71E-02 | -1.194E-02 | 0 |
| 5 | 1.231 | -5.678E-02 | -2.117E-02 | 3.793E-02 | -1.508E-02 | 0 |
| 6 | 4.156 | 6.791E-02 | -4.237E-02 | 2.236E-02 | -6.058E-03 | 8.176E-04 |
| 7 | -5.04 | -3.991E-02 | 1.997E-02 | -7.585E-03 | 4.472E-03 | -7.566E-04 |
| 8 | -7.552 | -7.152E-02 | 1.502E-02 | -3.278E-04 | -1.776E-04 | 7.209E-06 |
| 9 | -4.901 | -5.123E-02 | 1.238E-02 | -2.467E-03 | 2.956E-04 | -1.799E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.256 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
