# Camera lens, 5 elements, 2.44 mm

- lens: US12320959B2/example-8
- source: US12320959B2
- example: Example 8, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging system". It has 5
elements with spherical surfaces only. The focal length is 2.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.7128 | 0.4203 | 1.62 / 23.5 | 1 in the patent, element 1, conic |
| 3 | 4.3151 | 0.2421 | air | 2 in the patent, conic |
| 4 | -10.5328 | 0.22 | 1.63 / 20.4 | 3 in the patent, element 2, conic |
| 5 | -21.8161 | 0.2235 | air | 4 in the patent, conic |
| 6 | 3.815 | 0.3549 | 1.63 / 20.4 | 5 in the patent, element 3, conic |
| 7 | 186.6171 | 0.2448 | air | 6 in the patent, conic |
| 8 | -1.3411 | 0.6649 | 1.62 / 23.5 | 7 in the patent, element 4, conic |
| 9 | -0.9309 | 0.03 | air | 8 in the patent, conic |
| 10 | 1.4358 | 0.4867 | 1.62 / 23.5 | 9 in the patent, element 5, conic |
| 11 | 0.8085 | 0.5397 | air | 10 in the patent, conic |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.2631 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1.856 |
| 3 | -95.5881 |
| 4 | 92.6518 |
| 5 | 99 |
| 6 | -20.7715 |
| 7 | 99 |
| 8 | 0.0215 |
| 9 | -1.8511 |
| 10 | -0.6412 |
| 11 | -3.6464 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.4 | mm | 0.259 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.14 | mm | 0.0491 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
