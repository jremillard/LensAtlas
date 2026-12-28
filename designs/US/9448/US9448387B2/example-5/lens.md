# Miniature camera lens, 6 elements, 4.37 mm, f/2.2

- lens: US9448387B2/example-5
- source: US9448387B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 2.2
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.37 mm at f/2.2, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.241 | 0.516 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -4.985 | 0.126 | air | stop, asphere |
| 3 | -6.668 | 0.661 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -2.148 | 0.039 | air | asphere |
| 5 | -8.367 | 0.266 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.795 | 0.537 | air | asphere |
| 7 | -2.277 | 0.6 | 1.6142 / 26 | element 4, asphere |
| 8 | -2.121 | 0.079 | air | asphere |
| 9 | 2.976 | 1.046 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.478 | 0.323 | air | asphere |
| 11 | 8.693 | 0.333 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.718 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.804 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.24E-02 | -3.561E-03 | -4.105E-02 | 2.229E-02 | 1.015E-02 | -2.219E-02 | 9.826E-03 |
| 2 | 0 | -2.277E-02 | 1.217E-03 | -2.958E-02 | 1.92E-02 | 2.777E-02 | -5.131E-02 | 2.531E-02 |
| 3 | 0 | 4.057E-02 | -2.331E-02 | 2.368E-02 | -5.191E-02 | 2.219E-02 | -5.065E-03 | 3.361E-03 |
| 4 | 0 | -1.999E-02 | -2.216E-02 | 2.362E-03 | 6.018E-04 | -7.646E-04 | 9.933E-04 | -7.473E-04 |
| 5 | 0 | -1.534E-01 | 4.334E-02 | 2.356E-02 | -2.008E-04 | 1.323E-02 | -1.464E-02 | 3.39E-03 |
| 6 | 0 | -9.06E-02 | 3.803E-02 | 1.636E-04 | 2.065E-03 | -6.81E-03 | 6.321E-03 | -2.083E-03 |
| 7 | 0 | 1.571E-01 | -1.266E-01 | 8.5E-02 | -5.769E-02 | 1.034E-02 | 6.048E-03 | -1.843E-03 |
| 8 | 0 | 2.079E-02 | 1.705E-02 | -1.366E-02 | 1.449E-03 | -1.039E-03 | 2.668E-04 | 2.576E-04 |
| 9 | 0 | -1.522E-01 | 5.417E-02 | -2.064E-02 | 1.903E-03 | -3.774E-04 | 1.755E-04 | -5.24E-07 |
| 10 | 0 | -1.234E-01 | 2.856E-02 | -8.516E-03 | 8.785E-04 | 2.087E-04 | -5.15E-05 | 2.699E-06 |
| 11 | 0 | -1.011E-01 | 1.532E-02 | 2.44E-04 | 2.708E-05 | -5.79E-05 | 6.509E-06 | -1.589E-07 |
| 12 | 0 | -8.566E-02 | 2.416E-02 | -3.64E-03 | 2.008E-04 | 9.192E-06 | -1.708E-06 | 6.523E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
