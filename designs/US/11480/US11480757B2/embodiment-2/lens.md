# Telephoto lens, 3 elements, 28.02 mm, f/3.26

- lens: US11480757B2/embodiment-2
- source: US11480757B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.02
- f_number: 3.26
- half_field_deg: 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The focal length is
28.02 mm at f/3.26, with a half field of 4.7 degrees.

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
- Half field: 4.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.63 | air | stop |
| 2 | 6.003 | 2.08 | 1.565 / 41.9 | element 1, asphere |
| 3 | 7.795 | 0.982 | air | asphere |
| 4 | -23.292 | 0.534 | 1.596 / 27 | element 2, asphere |
| 5 | 14.593 | 0.493 | air | asphere |
| 6 | 11.435 | 1.465 | 1.804 / 46.5 | element 3 |
| 7 | -757.877 | 2 | air |  |
| 8 | infinity | 13.21 | 1.676 / 53.5 |  |
| 9 | infinity | 13.278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.21316 | -7.0712E-04 | 6.3779E-05 | -2.3011E-06 | 0 | 0 | 0 | 0 |
| 3 | 0 | -2.8167E-03 | 3.1113E-04 | -8.3675E-06 | 5.9202E-07 | -9.5055E-08 | 3.4903E-09 | -3.2404E-11 |
| 4 | -99 | 2.09E-03 | 5.8569E-05 | -2.8622E-07 | -3.8378E-07 | 0 | 0 | 0 |
| 5 | 10.769 | 4.6887E-03 | -1.8663E-04 | 6.3691E-07 | -4.9581E-08 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | -3.4366E-13 |
| 4 | 0 |
| 5 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.02 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 32.56 | mm | 0.26 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.98 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.02 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
