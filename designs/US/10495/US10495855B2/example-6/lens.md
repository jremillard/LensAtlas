# Miniature camera lens, 7 elements, 6.784 mm, f/2.41

- lens: US10495855B2/example-6
- source: US10495855B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.784
- f_number: 2.41
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 6.784 mm at f/2.41, with a half field of 41.1 degrees.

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
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.551 | 0.656 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -19.094 | -0.009 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 3.42 | 0.465 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 2.777 | 0.592 | air | asphere |
| 6 | -61.014 | 1.211 | 1.5346 / 56.16 | element 3, asphere |
| 7 | -3.5 | 0.052 | air | asphere |
| 8 | -7.043 | 0.867 | 1.6142 / 25.58 | element 4, asphere |
| 9 | 20.788 | 0.503 | air | asphere |
| 10 | -3.693 | 1.224 | 1.5346 / 56.16 | element 5, asphere |
| 11 | -1.929 | 0.053 | air | asphere |
| 12 | 16.832 | 0.829 | 1.6142 / 25.58 | element 6, asphere |
| 13 | 7.928 | 0.537 | air | asphere |
| 14 | 6.4006 | 1 | 1.5346 / 56.16 | element 7, asphere |
| 15 | 2.3387 | 0.8 | air | asphere |
| 16 | infinity | 0.3 | 1.564 / 51.3 |  |
| 17 | infinity | 0.773 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.835E-03 | -1.993E-03 | 7.5E-04 | -1.947E-04 | 0 | 0 | 0 |
| 2 | 0 | 4.028E-03 | -3.504E-04 | -4.328E-04 | -2.621E-05 | 0 | 0 | 0 |
| 4 | 0 | -1.959E-02 | 4.377E-03 | -1.64E-03 | 7.274E-05 | 0 | 0 | 0 |
| 5 | 0 | -2.873E-02 | 4.153E-03 | -1.392E-03 | 4.673E-05 | 0 | 0 | 0 |
| 6 | 0 | -1.476E-03 | -1.217E-03 | -1.763E-04 | 0 | 0 | 0 | 0 |
| 7 | 0 | -4.28E-04 | -2.006E-03 | -2.511E-04 | 0 | 0 | 0 | 0 |
| 8 | 0 | -2.07E-02 | 5.45E-05 | -4.224E-04 | 5.841E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.648E-02 | 1.379E-03 | -1.328E-04 | 1.979E-05 | 0 | 0 | 0 |
| 10 | 0 | 1.209E-03 | 1.954E-03 | -3.294E-05 | -4.819E-06 | 0 | 0 | 0 |
| 11 | -2.602 | -1.182E-02 | 1.76E-03 | 1.226E-04 | -1.221E-05 | -8.281E-07 | 5.965E-08 | 0 |
| 12 | 0 | 2.749E-03 | -7.283E-04 | 3.11E-05 | -1.901E-06 | 6.359E-08 | 0 | 0 |
| 13 | 0 | -3.373E-03 | -1.473E-04 | 5.12E-06 | -2.92E-07 | 2.409E-08 | -5.741E-10 | 0 |
| 14 | 0 | -1.657E-02 | 6.112E-04 | 8.132E-06 | -9.332E-07 | 1.231E-08 | 2.203E-10 | -4.533E-12 |
| 15 | -4.83 | -8.723E-03 | 5.285E-04 | -2.169E-05 | 5.06E-07 | -6.843E-09 | 5.44E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.784 | mm | 0.0271 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.1 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the index of surface 12 is 1.6142; the patent prints 1.6112. US9110271B2
  prints the same lens with 1.6142. The other lenses of the same plastic in this patent have 1.6142
  too, and only then does the printed focal length 6.784 come out (6.7836 instead of 6.7777).
