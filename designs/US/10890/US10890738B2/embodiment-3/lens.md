# Miniature camera lens, 5 elements, 6.11 mm, f/2.38

- lens: US10890738B2/embodiment-3
- source: US10890738B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.11
- f_number: 2.38
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.11 mm at f/2.38, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.524 | air | stop |
| 2 | 1.818 | 1.2 | 1.534 / 55.9 | element 1, asphere |
| 3 | -142.576 | 0.276 | air | asphere |
| 4 | 14.068 | 0.2 | 1.642 / 22.5 | element 2, asphere |
| 5 | 3.306 | 0.273 | air | asphere |
| 6 | infinity | 0.088 | air |  |
| 7 | -8.339 | 0.2 | 1.688 / 18.7 | element 3, asphere |
| 8 | 8.217 | 0.285 | air | asphere |
| 9 | 5.647 | 1.716 | 1.688 / 18.7 | element 4, asphere |
| 10 | -178.818 | 0.503 | air | asphere |
| 11 | 2.431 | 0.302 | 1.559 / 40.4 | element 5, asphere |
| 12 | 1.734 | 0.6 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.052256 | 1.6392E-04 | 1.3271E-03 | -1.5391E-03 | 9.7061E-04 | -2.6803E-04 | 0 | 0 |
| 3 | 0 | 3.4264E-02 | -3.1827E-02 | 2.0344E-02 | -7.6761E-03 | 1.0305E-03 | 0 | 0 |
| 4 | 90 | 6.6584E-02 | -1.458E-01 | 1.6895E-01 | -1.0861E-01 | 4.851E-02 | -1.197E-02 | 0 |
| 5 | -40.658 | 1.8257E-01 | -3.3701E-01 | 4.5789E-01 | -3.3098E-01 | 1.3568E-01 | 0 | 0 |
| 7 | -4.5535 | -9.6896E-02 | 1.1379E-01 | 9.8842E-03 | -7.38E-02 | 4.4448E-02 | 0 | 0 |
| 8 | 0 | -8.777E-02 | 1.6189E-01 | -1.6853E-02 | -7.7247E-02 | 5.7645E-02 | -1.6206E-02 | 0 |
| 9 | 0 | -2.9762E-02 | 2.7502E-02 | -4.5589E-03 | -5.4645E-03 | 3.7158E-03 | -8.2292E-04 | 0 |
| 10 | -1 | -2.1651E-02 | 1.7944E-02 | -6.8061E-03 | 1.4742E-03 | -2.8318E-06 | -3.4922E-05 | 0 |
| 11 | -2.2479 | -2.2765E-01 | 8.6142E-02 | -1.2129E-02 | -3.789E-03 | 2.0872E-03 | -3.3522E-04 | 1.6847E-05 |
| 12 | -1.3919 | -2.3965E-01 | 1.1776E-01 | -4.5121E-02 | 1.2455E-02 | -2.3456E-03 | 2.6612E-04 | -1.3272E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.11 | mm | 0.0244 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.78 | mm | 0.0542 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.99 | mm | 0.0479 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.99 | mm | 0.0639 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.83 | mm | 0.103 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
