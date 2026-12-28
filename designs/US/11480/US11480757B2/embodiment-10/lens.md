# Telephoto lens, 3 elements, 29.02 mm, f/3.63

- lens: US11480757B2/embodiment-10
- source: US11480757B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.02
- f_number: 3.63
- half_field_deg: 4.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 2 aspheric surfaces. The focal length is
29.02 mm at f/3.63, with a half field of 4.9 degrees.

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
- Half field: 4.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.703 | 2.278 | 1.714 / 38.9 | element 1, asphere |
| 2 | -34.481 | 0.02 | air | asphere |
| 3 | -128.847 | 0.602 | 1.728 / 28.3 | element 2 |
| 4 | 6.178 | 1.45 | air |  |
| 5 | -10.879 | 0.9 | 1.691 / 54.9 | element 3 |
| 6 | -9.071 | -0.316 | air |  |
| 7 | infinity | 5 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.145 | 1.517 / 64.2 |  |
| 11 | infinity | 9.953 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.19859 | -1.5354E-04 | 3.8293E-06 | -1.771E-06 | 2.4117E-07 | -1.5391E-08 | 4.0608E-10 | 0 |
| 2 | 0 | 3.2337E-04 | 5.8236E-06 | -3.6193E-06 | 7.4901E-07 | -7.3748E-08 | 3.5986E-09 | -6.6155E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.02 | mm | 0.116 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.04 | mm | 0.0643 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.08 | mm | 0.0646 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 65.62 | mm | 0.525 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
