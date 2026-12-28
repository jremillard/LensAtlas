# Miniature camera lens, 5 elements, 2.752 mm, f/1.2

- lens: US9983388B2/embodiment-6
- source: US9983388B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.752
- f_number: 1.2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.752 mm at
f/1.2, with a half field of 42.5 degrees.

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
- Half field: 42.5005 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.931224926 | 6.82 | 1.565 / 58 | element 1, asphere |
| 2 | 2.01645035 | 6.489 | air | asphere |
| 3 | infinity | 0.193 | air | stop |
| 4 | 6.082300263 | 3.958 | 1.565 / 58 | element 2, asphere |
| 5 | -2.737269691 | 0.474 | air | asphere |
| 6 | 5.360905451 | 0.826 | 1.661 / 20.4 | element 3, asphere |
| 7 | 1.633522147 | 0.362 | air | asphere |
| 8 | 4.661456426 | 2.532 | 1.565 / 58 | element 4, asphere |
| 9 | -8.019288569 | 0.05 | air | asphere |
| 10 | 4.822492832 | 1.16 | 1.565 / 58 | element 5, asphere |
| 11 | 28.42068623 | 0.8 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 0.465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.727666 | 5.963398E-05 | 8.132779E-08 | -4.322478E-08 | 2.620712E-10 |
| 2 | -0.6758088 | 5.928145E-04 | -1.805278E-04 | 1.343757E-05 | -3.271241E-06 |
| 4 | -2.334358 | 1.494787E-04 | -2.842934E-04 | 3.454144E-05 | -5.337136E-06 |
| 5 | -4.370859 | -1.512831E-03 | -3.146138E-04 | 2.282716E-05 | -1.536237E-06 |
| 6 | -33.08784 | -6.712062E-03 | 2.68774E-04 | -4.248604E-05 | 2.477112E-06 |
| 7 | -3.673159 | 1.476895E-03 | -7.485485E-05 | 1.999054E-06 | -8.00938E-07 |
| 8 | -1.545853 | 4.317791E-03 | -1.006827E-04 | -3.508732E-05 | 2.234766E-06 |
| 9 | 1.181958 | -1.502626E-04 | 3.186718E-05 | -1.951602E-05 | 2.520988E-06 |
| 10 | -0.3296472 | -4.195235E-03 | 1.110697E-03 | 1.566254E-05 | -5.421029E-06 |
| 11 | -50 | 3.768893E-03 | 1.660387E-03 | 5.667604E-05 | 5.265526E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7521 | mm | 0.011 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.49 | mm | 0.0519 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.87 | mm | 0.031 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.07 | mm | 0.0806 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
