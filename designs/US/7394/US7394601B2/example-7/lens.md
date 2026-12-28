# Telephoto lens, 15 elements, 294 mm, f/4.14

- lens: US7394601B2/example-7
- source: US7394601B2
- example: Numerical Example 7, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.14
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 15 elements and one aspheric surface. The focal length is 294 mm at
f/4.14, with a half field of 4.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3 | 1.586 / 58.6 |  |
| 2 | infinity | 0.15 | air |  |
| 3 | 180.91 | 8 | 1.58808 / 62.1 | element 1 |
| 4 | -233.927 | 0.15 | air |  |
| 5 | 61.72 | 9.98 | 1.566 / 63.5 | element 2 |
| 6 | 364.26 | 1.58 | 1.89349 | element 3 |
| 7 | 20917.13 | 0.98 | air | asphere |
| 8 | -684.184 | 3.4 | 1.85 / 23 | element 4 |
| 9 | 84.195 | 0.15 | air |  |
| 10 | 47.964 | 7.89 | 1.50739 / 59 | element 5 |
| 11 | 115.288 | 4.17 | air |  |
| 12 | 41.271 | 3 | 1.885 / 41 | element 6 |
| 13 | 31.864 | 12.48 | air |  |
| 14 | infinity | 4 | air | stop |
| 15 | 180.508 | 2.87 | 1.79136 / 24.6 | element 7 |
| 16 | -307.11 | 2 | 1.885 / 41 | element 8 |
| 17 | 81.708 | 31.87 | air |  |
| 18 | 66.734 | 1.6 | 1.85 / 23 | element 9 |
| 19 | 23.734 | 6.38 | 1.60728 / 36 | element 10 |
| 20 | -107.697 | 0.15 | air |  |
| 21 | 91.352 | 3.71 | 1.85911 / 26.1 | element 11 |
| 22 | -57.206 | 1.5 | 1.78 / 50 | element 12 |
| 23 | 27.071 | 8.29 | air |  |
| 24 | -36.781 | 1.5 | 1.78 / 50 | element 13 |
| 25 | -105.589 | 0.15 | air |  |
| 26 | 52.467 | 11.13 | 1.50513 / 60.9 | element 14 |
| 27 | -18.503 | 1.8 | 1.487 / 70.4 | element 15 |
| 28 | -87.737 | 72.172922 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.1818E-08 | -1.20229E-11 | 2.50052E-17 | 2.04744E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
