# Miniature camera lens, 6 elements, 4.89 mm, f/2.4

- lens: US9939614B2/example-1
- source: US9939614B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 2.4
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens for forming an image on
an imaging element". It has 6 elements and 12 aspheric surfaces. The focal length is 4.89 mm at
f/2.4, with a half field of 31.5 degrees.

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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.574 | 0.912 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 10.826 | 0.295 | air | stop, asphere |
| 3 | -4.771 | 0.473 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -1.685 | 0.048 | air | asphere |
| 5 | -1.795 | 0.816 | 1.6355 / 23.9 | element 3, asphere |
| 6 | -5.058 | 0.331 | air | asphere |
| 7 | -3.211 | 0.357 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -4.669 | 0.054 | air | asphere |
| 9 | -12.945 | 0.256 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.882 | 0.066 | air | asphere |
| 11 | 3.249 | 1.4 | 1.6142 / 26 | element 6, asphere |
| 12 | 3.662 | 0.2 | air | asphere |
| 13 | infinity | 0.238 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.198E-03 | -6.154E-03 | -3.882E-03 | 2.628E-02 | -2.072E-02 | 3.65E-03 | 2.137E-04 |
| 2 | 0 | 1.547E-02 | -1.957E-02 | 1.607E-02 | -3.709E-02 | 6.649E-03 | 3.695E-03 | 1.587E-02 |
| 3 | 0 | -5.861E-02 | 1.589E-01 | -5.613E-01 | 5.298E-01 | -5.491E-02 | -8.742E-02 | -6.561E-02 |
| 4 | 0 | -7.337E-04 | -9.644E-02 | 9.046E-02 | -6.969E-02 | 4.672E-02 | -1.785E-03 | -5.654E-02 |
| 5 | 0 | -1.408E-02 | -6.729E-02 | 1.273E-01 | -1.282E-01 | -1.172E-02 | 1.591E-01 | -1.749E-01 |
| 6 | 0 | 2.366E-03 | 2.186E-02 | -3.262E-03 | 2.157E-02 | -7.062E-03 | -6.923E-03 | 3.009E-03 |
| 7 | 0 | -1.925E-02 | -7.628E-03 | 1.018E-02 | 7.098E-03 | -2.338E-03 | -5.498E-04 | 7.686E-05 |
| 8 | 0 | -4.767E-02 | 6.429E-03 | -2.408E-03 | 1.42E-03 | 8.694E-04 | 1.406E-04 | -1.457E-04 |
| 9 | 0 | -5.522E-02 | -1.534E-02 | 2.429E-03 | 3.614E-03 | -1.818E-04 | -1.73E-04 | 1.29E-05 |
| 10 | 0 | -8.64E-02 | 5.682E-03 | 2.436E-03 | 4.996E-05 | -5.492E-05 | -2.328E-05 | -2.479E-06 |
| 11 | 0 | -9.98E-02 | 1.842E-02 | 5.236E-04 | -2.064E-04 | -3.175E-05 | -9.304E-06 | -1.065E-06 |
| 12 | 0 | -4.166E-02 | 2.987E-03 | -4.374E-05 | 1.386E-05 | -1.728E-06 | -4.773E-07 | 3.362E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
