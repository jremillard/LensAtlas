# Miniature camera lens, 6 elements, 3.87 mm, f/2.25

- lens: US10203482B2/example-10
- source: US10203482B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.25
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.87 mm at f/2.25, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.255 | air | stop |
| 2 | 1.449 | 0.561 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 6.921 | 0.052 | air | asphere |
| 4 | 5.94 | 0.223 | 1.6391 / 23.25 | element 2, asphere |
| 5 | 2.447 | 0.238 | air | asphere |
| 6 | 4.064 | 0.36 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 9.057 | 0.348 | air | asphere |
| 8 | -55.532 | 0.32 | 1.6391 / 23.25 | element 4, asphere |
| 9 | 16.329 | 0.208 | air | asphere |
| 10 | 16.659 | 0.488 | 1.5348 / 55.66 | element 5, asphere |
| 11 | -1.458 | 0.05 | air | asphere |
| 12 | -27.461 | 0.55 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.119 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -8.459E-03 | 3.763E-02 | -1.617E-01 | 2.492E-01 | -1.719E-01 | 0 | 0 |
| 3 | 0 | -3.124E-01 | 8.122E-01 | -9.87E-01 | 3.793E-01 | 0 | 0 | 0 |
| 4 | 0 | -4.54E-01 | 1.359E+00 | -1.7E+00 | 8.318E-01 | -5.708E-02 | 0 | 0 |
| 5 | 0 | -2.715E-01 | 8.932E-01 | -1.136E+00 | 8.266E-01 | -2.327E-01 | 0 | 0 |
| 6 | 0 | -2.231E-01 | 2.687E-01 | -3.925E-01 | 5.29E-01 | -2.335E-01 | 0 | 0 |
| 7 | 0 | -1.256E-01 | -2.083E-02 | 9.294E-02 | -8.488E-02 | 7.342E-02 | 0 | 0 |
| 8 | 0 | -1.079E-01 | -5.051E-02 | 1.834E-01 | -3.154E-01 | 2.542E-01 | -8.38E-02 | 0 |
| 9 | 0 | -1.919E-01 | 1.824E-01 | -2.823E-01 | 3.285E-01 | -2.089E-01 | 6.761E-02 | -8.947E-03 |
| 10 | 0 | 7.893E-03 | -2.672E-02 | -2.118E-02 | 7.638E-03 | 0 | 0 | 0 |
| 11 | -10.01 | 9.096E-02 | -1.761E-02 | -1.664E-02 | -6.499E-03 | 1.074E-02 | -3.436E-03 | 3.479E-04 |
| 12 | 0 | -1.493E-01 | 3.817E-02 | 2.212E-02 | -1.328E-02 | 2.522E-03 | -1.659E-04 | -4.711E-07 |
| 13 | -7.644 | -1.185E-01 | 6.793E-02 | -3.208E-02 | 9.915E-03 | -1.866E-03 | 1.92E-04 | -8.201E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.7 deg | 3.14 | mm | 0.0628 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
