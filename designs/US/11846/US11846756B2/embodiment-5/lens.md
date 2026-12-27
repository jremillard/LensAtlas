# Camera lens, 6 elements, 3.48 mm

- lens: US11846756B2/embodiment-5
- source: US11846756B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Camera lens assembly". It has 6
elements with spherical surfaces only. The focal length is 3.48 mm.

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
| 1 | infinity | 0.04 | air | stop in the patent, stop |
| 2 | 1.9326 | 0.495 | 1.55 / 51.1 | 1 in the patent, element 1, conic |
| 3 | -120 | 0.0723 | air | 2 in the patent, conic |
| 4 | -20.5603 | 0.3794 | 1.55 / 55.5 | 3 in the patent, element 2, conic |
| 5 | -7.2664 | 0.03 | air | 4 in the patent, conic |
| 6 | 10.8835 | 0.25 | 1.66 / 20.4 | 5 in the patent, element 3, conic |
| 7 | 3.17 | 0.2907 | air | 6 in the patent, conic |
| 8 | 20.1885 | 0.4285 | 1.61 / 28.4 | 7 in the patent, element 4, conic |
| 9 | 6.4794 | 0.3024 | air | 8 in the patent, conic |
| 10 | 2.3184 | 0.5359 | 1.56 / 42.7 | 9 in the patent, element 5, conic |
| 11 | -3.7098 | 0.4174 | air | 10 in the patent, conic |
| 12 | -5.6196 | 0.3138 | 1.54 / 56.1 | 11 in the patent, element 6, conic |
| 13 | 1.6791 | 0.1579 | air | 12 in the patent, conic |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.6309 |
| 3 | 99 |
| 4 | -61.307 |
| 5 | -13.8306 |
| 6 | 95.1124 |
| 7 | 5.83 |
| 8 | -44.1994 |
| 9 | 12.144 |
| 10 | -12.4999 |
| 11 | -16.8121 |
| 12 | 3.5215 |
| 13 | -10.4313 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.41 | mm | 0.163 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.79 | mm | 0.126 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
