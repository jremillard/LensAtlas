# Miniature camera lens, 6 elements, 5.24 mm, f/2.4

- lens: US9939614B2/example-5
- source: US9939614B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: 2.4
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens for forming an image on
an imaging element". It has 6 elements and 12 aspheric surfaces. The focal length is 5.24 mm at
f/2.4, with a half field of 29.8 degrees.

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
- Half field: 29.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.172 | 0.769 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 4.25 | 0.239 | air | stop, asphere |
| 3 | 5.836 | 0.522 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -3.421 | 0.064 | air | asphere |
| 5 | -2.186 | 0.459 | 1.6355 / 23.9 | element 3, asphere |
| 6 | -4.857 | 0.272 | air | asphere |
| 7 | 1.936 | 0.443 | 1.5346 / 56.1 | element 4, asphere |
| 8 | 1.719 | 0.701 | air | asphere |
| 9 | 100 | 0.3 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 3.123 | 0.097 | air | asphere |
| 11 | 4.309 | 1.017 | 1.6142 / 26 | element 6, asphere |
| 12 | 5.968 | 0.119 | air | asphere |
| 13 | infinity | 0.238 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.768 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.088E-02 | -1.023E-02 | -8.691E-03 | 9.684E-03 | -1.055E-02 | 5.032E-03 | -6.71E-04 |
| 2 | 0 | -6.691E-02 | -2.916E-02 | -8.868E-03 | 1.548E-02 | 3.994E-02 | -4.925E-02 | 1.734E-02 |
| 3 | 0 | -7.488E-02 | -1.912E-02 | -6.041E-02 | 1.502E-01 | -7.925E-02 | 1.589E-03 | 7E-03 |
| 4 | 0 | -1.569E-02 | -7.574E-02 | 1.218E-01 | -9.81E-02 | 9.445E-03 | 2.847E-02 | -1.049E-02 |
| 5 | 0 | 1.285E-01 | -1.224E-01 | 1.366E-01 | -1.031E-01 | -2.725E-02 | 8.106E-02 | -2.887E-02 |
| 6 | 0 | 5.791E-02 | -2.348E-02 | 2.772E-03 | 4.828E-03 | -9.735E-03 | 1.406E-02 | -3.998E-03 |
| 7 | 0 | -1.189E-01 | 5.063E-03 | -1.046E-02 | 1.359E-03 | -9.423E-04 | 3.641E-03 | -1.316E-03 |
| 8 | 0 | -8.514E-02 | -9.069E-03 | 5.478E-04 | 1.167E-03 | 8.254E-05 | -5.007E-05 | -4.482E-05 |
| 9 | 0 | -5.123E-02 | 3.968E-03 | -1.517E-03 | -3.192E-04 | 9.384E-05 | 3.503E-06 | 4.323E-05 |
| 10 | 0 | -1.11E-01 | 2.878E-02 | -8.182E-03 | 1.074E-03 | 5.791E-05 | 3.028E-05 | -2.305E-05 |
| 11 | 0 | -9.515E-02 | 1.817E-02 | -1.045E-03 | 1.014E-04 | -1.021E-04 | 2.363E-05 | -8.053E-06 |
| 12 | 0 | -4.547E-02 | 5.453E-03 | -2.136E-04 | -5.78E-05 | 7.868E-06 | -6.854E-07 | 2.237E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.021 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
