# Miniature camera lens, 4 elements, 3.87 mm, f/2.4

- lens: US9134509B2/example-2
- source: US9134509B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.4
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.87 mm at f/2.4, with a half field of 37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.769 | 0.314 | 1.5351 / 56.1 | element 1, asphere |
| 2 | -2.311 | 0.065 | air | asphere |
| 3 | 1.559 | 0.692 | 1.5351 / 56.1 | element 2, stop, asphere |
| 4 | 18.405 | 0.733 | air | asphere |
| 5 | -0.595 | 0.283 | 1.6142 / 26 | element 3, asphere |
| 6 | -0.889 | 0.05 | air | asphere |
| 7 | 2.832 | 0.82 | 1.5351 / 56.1 | element 4, asphere |
| 8 | -22.91 | 0.2 | air | asphere |
| 9 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 10 | infinity | 2.179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.102 | -1.396E-02 | 1.004E-03 | 2.828E-03 | -3.52E-04 | 0 | 0 | 0 |
| 2 | 0 | 5.59E-02 | -1.477E-02 | 7.12E-03 | -2.292E-04 | 0 | 0 | 0 |
| 3 | -3.306 | 4.392E-02 | 8.458E-03 | -3.497E-03 | -3.472E-02 | 0 | 0 | 0 |
| 4 | 0 | -6.996E-02 | -7.308E-02 | 7.469E-02 | -6.488E-02 | 0 | 0 | 0 |
| 5 | -2.444 | -5.005E-01 | 6.61E-01 | 6.555E-01 | -1.611E+00 | 4.936E-01 | 6.199E-01 | -3.533E-01 |
| 6 | -0.768 | 6.611E-02 | 2.925E-01 | 1.666E-01 | -3.39E-01 | 1.11E-01 | 3.197E-02 | -1.779E-02 |
| 7 | -71.94 | 1.354E-02 | 6.745E-03 | -6.162E-03 | 1.824E-03 | 7.195E-05 | -1.196E-04 | 1.448E-05 |
| 8 | 0 | -3.515E-02 | 2.49E-02 | -8.332E-03 | 7.898E-04 | 2.375E-04 | -4.146E-05 | -6.818E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
