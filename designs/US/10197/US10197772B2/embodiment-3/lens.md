# Camera lens, 5 elements, 5.99 mm, f/1.65

- lens: US10197772B2/embodiment-3
- source: US10197772B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 1.65
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens system,
image capturing unit and electronic device". It has 5 elements and 6 aspheric surfaces. The focal
length is 5.99 mm at f/1.65, with a half field of 28.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.675 | 1.232 | 1.497 / 81.6 | element 1 |
| 2 | 3.673 | 3.306 | air |  |
| 3 | -2.221 | 1.065 | 1.639 / 23.5 | element 2, asphere |
| 4 | -3.596 | 0.08 | air | asphere |
| 5 | 11.782 | 2.52 | 1.772 / 49.6 | element 3 |
| 6 | -11.782 | 0.145 | air |  |
| 7 | infinity | 2.746 | air | stop |
| 8 | 5.591 | 3.431 | 1.534 / 55.9 | element 4, asphere |
| 9 | -4.369 | -0.856 | air | asphere |
| 10 | infinity | 0.983 | air |  |
| 11 | -3.391 | 0.834 | 1.639 / 23.5 | element 5, asphere |
| 12 | -11.847 | 2 | air | asphere |
| 13 | infinity | 0.55 | 1.517 / 64.2 |  |
| 14 | infinity | 0.3 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.2 |  |
| 16 | infinity | 2.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.77965 | 7.7211E-03 | 0 | 0 | 0 |
| 4 | -1.0293 | 4.1776E-03 | 0 | 0 | 0 |
| 8 | 0.51957 | -2.6297E-04 | -1.0189E-05 | -5.8637E-06 | 0 |
| 9 | -0.63626 | -1.8987E-03 | 7.1706E-04 | -3.4402E-05 | 0 |
| 11 | -3.6341 | -2.7865E-03 | 3.9875E-04 | 1.2995E-05 | -2.2572E-06 |
| 12 | -5.6783 | 8.5502E-03 | -8.1453E-04 | 8.8724E-05 | -4.2475E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.78 | mm | 0.126 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.03 | mm | 0.104 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.22 | mm | 0.0418 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.74 | mm | 0.0619 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
