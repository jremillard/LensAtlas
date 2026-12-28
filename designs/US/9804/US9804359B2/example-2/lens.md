# Miniature camera lens, 6 elements, 4.1 mm, f/2.4

- lens: US9804359B2/example-2
- source: US9804359B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.4
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.1 mm at f/2.4, with a half field of 43.5 degrees.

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
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.79 | 0.437 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 40.893 | 0.032 | air | asphere |
| 3 | 10.028 | 0.23 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 2.731 | 0.274 | air | asphere |
| 5 | 3.107 | 0.25 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 2.875 | 0.084 | air | asphere |
| 7 | 13.89 | 1.257 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -3.897 | 0.463 | air | asphere |
| 9 | 5.658 | 0.792 | 1.6355 / 23.9 | element 5, asphere |
| 10 | -125.958 | 0.28 | air | asphere |
| 11 | -3.7 | 0.293 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.431 | 0.2 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.405E-03 | 1.264E-02 | -2.786E-02 | 7.295E-03 | 4.204E-03 | -9.164E-03 | -5.064E-03 |
| 2 | 0 | 1.951E-01 | -4.906E-01 | 5.753E-01 | -3.719E-01 | 9.822E-02 | 3.144E-04 | -7.748E-03 |
| 3 | 0 | 2.055E-01 | -5.026E-01 | 6.028E-01 | -3.329E-01 | 4.557E-02 | 3.255E-02 | -6.339E-03 |
| 4 | 0 | 5.235E-02 | -1.032E-01 | 1.52E-01 | -6.042E-02 | -3.983E-03 | 4.823E-03 | 4.121E-03 |
| 5 | 0 | -1.137E-01 | -5.074E-02 | 6.169E-02 | -5.825E-02 | 5.457E-02 | -4.166E-02 | 1.137E-02 |
| 6 | 0 | -8.736E-02 | -1.853E-02 | -4.928E-04 | 1.702E-02 | -1.273E-02 | 2.054E-03 | 1.694E-03 |
| 7 | 0 | 1.833E-03 | 2.29E-02 | -2.537E-02 | 1.002E-02 | -2.126E-04 | 3.026E-04 | -3.031E-04 |
| 8 | 0 | -5.047E-02 | 3.146E-02 | -1.525E-02 | 6.97E-03 | -4.417E-04 | -6.395E-04 | 1.348E-04 |
| 9 | 0 | -7.988E-02 | 1.001E-02 | -8.404E-03 | 8.307E-04 | 1.019E-03 | -4.627E-04 | 6.435E-05 |
| 10 | 0 | 1.647E-03 | -1.225E-02 | 1.6E-03 | 2.566E-05 | 8.805E-07 | 1.014E-08 | -1.521E-07 |
| 11 | 0 | -5.806E-03 | 1.867E-03 | 5.148E-05 | 6.424E-06 | -3.327E-06 | 1.679E-07 | 1.18E-09 |
| 12 | 0 | -5.529E-02 | 1.079E-02 | -1.311E-03 | 6.495E-05 | -4.44E-07 | 1.105E-08 | -6.683E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.487 | mm | 0.0279 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.979 | mm | 0.0478 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -115.582 | mm | 0.925 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.836 | mm | 0.0467 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.54 | mm | 0.0683 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.283 | mm | 0.0263 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
