# Miniature camera lens, 6 elements, 4.95 mm, f/2.1

- lens: US10209489B2/example-1
- source: US10209489B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.1
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.95 mm at f/2.1, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.822 | 0.672 | 1.5348 / 55.7 | element 1, stop, asphere |
| 2 | 215.129 | 0.036 | air | asphere |
| 3 | 4.427 | 0.197 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 2.099 | 0.466 | air | asphere |
| 5 | 20.642 | 0.637 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -8.523 | 0.245 | air | asphere |
| 7 | -3.102 | 0.477 | 1.5348 / 55.7 | element 4, asphere |
| 8 | -1.797 | 0.497 | air | asphere |
| 9 | -5.545 | 0.632 | 1.6142 / 25.6 | element 5, asphere |
| 10 | -50.095 | 0.304 | air | asphere |
| 11 | -2.626 | 0.6 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -50.199 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.579 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.968E-04 | 9.385E-03 | -7.04E-03 | 3.997E-03 | -2.454E-03 | 1.713E-03 | 1.041E-04 |
| 2 | 0 | -4.982E-02 | 2.174E-01 | -3.659E-01 | 3.902E-01 | -2.633E-01 | 1.083E-01 | -2.095E-02 |
| 3 | 0 | -1.471E-01 | 3.346E-01 | -4.447E-01 | 3.714E-01 | -1.633E-01 | 2.777E-02 | -2.182E-03 |
| 4 | 0 | -1.017E-01 | 1.539E-01 | -1.045E-01 | 2.251E-02 | 6.478E-02 | -5.225E-02 | 9.219E-03 |
| 5 | 0 | -5.026E-02 | -6.455E-03 | -2.755E-02 | 5.015E-02 | -4.373E-02 | 2.499E-02 | -4.95E-03 |
| 6 | 0 | -8.405E-02 | -1.203E-03 | -5.107E-02 | -3.497E-03 | 6.65E-02 | -4.482E-02 | 8.496E-03 |
| 7 | 0 | -4.505E-02 | 1.084E-01 | -1.707E-01 | 1.235E-01 | -3.303E-02 | -6.195E-04 | 2.504E-04 |
| 8 | 0 | 3.144E-02 | 8.787E-02 | -4.221E-02 | 1.442E-02 | -4.726E-03 | 7.987E-04 | 5.678E-06 |
| 9 | 0 | -1.001E-01 | 1.029E-01 | -5.582E-02 | 1.174E-02 | 4.091E-04 | -8.976E-04 | 1.675E-04 |
| 10 | 0 | -1.408E-01 | 8.693E-02 | -2.65E-02 | 2.669E-03 | 4.044E-04 | -1.205E-04 | 8.286E-06 |
| 11 | 0 | -6.456E-02 | 3.882E-02 | -7.518E-03 | 7.36E-04 | -1.123E-05 | -6.447E-06 | 6.216E-07 |
| 12 | 0 | 3.172E-03 | -4.995E-03 | 7.965E-04 | -3.215E-05 | -3.387E-06 | 3.331E-07 | -8.286E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.432 | mm | 0.0275 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.43 | mm | 0.0514 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.366 | mm | 0.0909 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.089 | mm | 0.0567 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.207 | mm | 0.0817 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.204 | mm | 0.0416 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
