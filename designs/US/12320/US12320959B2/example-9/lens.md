# Camera lens, 5 elements, 2.72 mm

- lens: US12320959B2/example-9
- source: US12320959B2
- example: Example 9, TABLE-US-00017 in text.md
- type: camera lens
- elements: 5
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging system". It has 5
elements with spherical surfaces only. The focal length is 2.72 mm.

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
| 1 | infinity | -0.26 | air | stop in the patent, stop |
| 2 | 1.6438 | 0.5332 | 1.62 / 23.5 | 1 in the patent, element 1, conic |
| 3 | 3.917 | 0.2445 | air | 2 in the patent, conic |
| 4 | -10.3252 | 0.22 | 1.63 / 20.4 | 3 in the patent, element 2, conic |
| 5 | -20.9459 | 0.2287 | air | 4 in the patent, conic |
| 6 | 5.0509 | 0.468 | 1.63 / 20.4 | 5 in the patent, element 3, conic |
| 7 | -11.8626 | 0.2724 | air | 6 in the patent, conic |
| 8 | -1.3035 | 0.536 | 1.62 / 23.5 | 7 in the patent, element 4, conic |
| 9 | -0.7816 | 0.1387 | air | 8 in the patent, conic |
| 10 | -469 | 0.65 | 1.62 / 23.5 | 9 in the patent, element 5, conic |
| 11 | 1.2713 | 0.4382 | air | 10 in the patent, conic |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.1616 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1.1939 |
| 3 | -58.922 |
| 4 | 94.2597 |
| 5 | 88.3212 |
| 6 | -22.3665 |
| 7 | 5.3073 |
| 8 | 0.0376 |
| 9 | -2.1663 |
| 10 | -99 |
| 11 | -4.5309 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00017 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.41 | mm | 0.259 | printed | TABLE-US-00017 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.65 | mm | 0.0452 | printed | TABLE-US-00017 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00017 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.05 | mm | 0.0164 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
