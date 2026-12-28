# Wide-angle lens, 6 elements, 2.3 mm, f/2.8

- lens: US10048466B2/embodiment-3
- source: US10048466B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3
- f_number: 2.8
- half_field_deg: 67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 6 aspheric surfaces.
The focal length is 2.3 mm at f/2.8, with a half field of 67 degrees.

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
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.753 | 0.6 | 1.729 / 54.5 | element 1, asphere |
| 2 | 3.452 | 10.336 | air | asphere |
| 3 | -41.186 | 2.373 | 1.634 / 23.8 | element 2, asphere |
| 4 | 24.388 | 0.1 | air | asphere |
| 5 | 5.612 | 4 | 1.847 / 23.8 | element 3 |
| 6 | 4.537 | 0.175 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.104 | 1.96 | 1.754 / 52.3 | element 4 |
| 9 | 82.169 | 0.1 | air |  |
| 10 | 4.53 | 3.628 | 1.62 / 60.3 | element 5 |
| 11 | -4.201 | 0.108 | air |  |
| 12 | -4.816 | 0.6 | 1.66 / 20.4 | element 6, asphere |
| 13 | 28.437 | 1.217 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.2 |  |
| 15 | infinity | 1.857 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -20 | -5.6409E-05 | 3.1076E-07 | 0 |
| 2 | -0.53838 | 6.7159E-05 | 2.5432E-06 | 0 |
| 3 | -20 | 1.3637E-03 | 2.6743E-05 | -6.1896E-07 |
| 4 | 10 | 1.8849E-03 | 5.616E-05 | 7.7362E-08 |
| 12 | 2.539 | -6.5429E-03 | 1.2512E-03 | 0 |
| 13 | -20 | -2.7501E-03 | 1.2963E-03 | -4.0331E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.57 | mm | 0.0446 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.83 | mm | 0.191 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.65 | mm | 0.317 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.18 | mm | 0.0334 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
