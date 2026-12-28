# Miniature camera lens, 4 elements, 4.63 mm, f/3.2

- lens: US7764442B2/example-3
- source: US7764442B2
- example: Practical Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Komatsulite Mfg. Co., Ltd. from the patent "Image taking lens". It has 4
elements and 8 aspheric surfaces. The focal length is 4.63 mm at f/3.2.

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
| 2 | 2.169 | 0.737 | 1.5331 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -7.337 | 0.041 | air | 2 in the patent, asphere |
| 4 | 7.316 | 0.384 | 1.6142 / 25.4 | 3 in the patent, element 2, asphere |
| 5 | 1.98 | 0.98 | air | 4 in the patent, asphere |
| 6 | -3.964 | 0.835 | 1.5331 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -1.025 | 0.029 | air | 6 in the patent, asphere |
| 8 | 2.449 | 0.419 | 1.5331 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.858 | 0.6 | air | 8 in the patent, asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 1.203804 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.7557 | -2.474E-03 | -6.411E-03 | 1.314E-02 | -3.03E-02 | 0 |
| 3 | 38.28 | -7.022E-03 | -1.661E-02 | 2.209E-02 | -1.118E-03 | 0 |
| 4 | 10.14 | -5.175E-02 | -1.9E-02 | 5.677E-02 | -8.378E-03 | 0 |
| 5 | 1.247 | -5.616E-02 | -2.088E-02 | 3.803E-02 | -1.403E-02 | 0 |
| 6 | 3.946 | 6.754E-02 | -4.164E-02 | 2.262E-02 | -5.939E-03 | 8.916E-04 |
| 7 | -5.558 | -4.046E-02 | 1.964E-02 | -7.657E-03 | 4.446E-03 | -7.675E-04 |
| 8 | -6.386 | -7.121E-02 | 1.502E-02 | -3.203E-04 | -1.73E-04 | 8.969E-06 |
| 9 | -5.172 | -5.222E-02 | 1.251E-02 | -2.441E-03 | 2.988E-04 | -1.77E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
