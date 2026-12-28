# Miniature camera lens, 5 elements, 5.5 mm, f/2.47

- lens: US10890738B2/embodiment-4
- source: US10890738B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 2.47
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.5 mm at f/2.47, with a half field of 22.3 degrees.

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
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.53 | air | stop |
| 2 | 1.319 | 0.798 | 1.545 / 56.1 | element 1, asphere |
| 3 | 39.583 | 0.036 | air | asphere |
| 4 | -31.433 | 0.225 | 1.669 / 19.4 | element 2, asphere |
| 5 | 6.793 | 0.467 | air | asphere |
| 6 | infinity | 0.141 | air |  |
| 7 | -3.729 | 0.235 | 1.639 / 23.5 | element 3, asphere |
| 8 | 16.099 | 0.948 | air | asphere |
| 9 | -5.481 | 0.553 | 1.669 / 19.4 | element 4, asphere |
| 10 | -2.564 | 0.054 | air | asphere |
| 11 | -2.168 | 0.28 | 1.544 / 56 | element 5, asphere |
| 12 | -12.955 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.014274 | -1.8903E-02 | 8.6771E-02 | -3.3632E-01 | 6.5509E-01 | -7.3738E-01 | 4.3535E-01 | -1.0962E-01 |
| 3 | 0 | 1.4664E-01 | -3.8412E-01 | 5.3506E-01 | -3.9963E-01 | 1.2118E-01 | -9.9945E-03 | 0 |
| 4 | 0 | 2.1271E-01 | -4.1275E-01 | 6.85E-01 | -6.0199E-01 | 2.684E-01 | -5.7238E-02 | 0 |
| 5 | 7.3562 | 1.335E-01 | -1.3425E-01 | 4.8687E-01 | -8.2617E-01 | 8.3563E-01 | -4.34E-01 | 0 |
| 7 | 2.1146 | 1.273E-01 | -1.6295E-01 | -2.3434E-02 | 1.7229E-01 | -5.6417E-01 | 0 | 0 |
| 8 | 0 | 2.1009E-01 | -7.2332E-02 | 8.3174E-02 | -6.2084E-02 | -2.4059E-01 | 2.2554E-01 | 0 |
| 9 | -1.2771 | -6.7589E-02 | 5.4068E-02 | -2.0275E-01 | 2.9638E-01 | -2.1525E-01 | 7.9859E-02 | -1.1729E-02 |
| 10 | -0.00068773 | -4.7659E-02 | -6.3244E-02 | 1.7384E-01 | -1.8936E-01 | 9.5995E-02 | -2.1701E-02 | 1.7502E-03 |
| 11 | -1 | -7.7705E-02 | -6.6311E-02 | 4.5682E-01 | -6.2743E-01 | 4.119E-01 | -1.4377E-01 | 2.5818E-02 |
| 12 | 0 | -1.054E-01 | 8.0899E-02 | -4.2656E-03 | -5.0008E-02 | 4.084E-02 | -1.5383E-02 | 2.9291E-03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | -1.8865E-03 |
| 12 | -2.2555E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.33 | mm | 0.0666 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.72 | mm | 0.0378 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.69 | mm | 0.0535 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.83 | mm | 0.0386 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
