# Camera lens, 5 elements, 2.2 mm

- lens: US12078784B2/example-6
- source: US12078784B2
- example: Example 6, TABLE-US-00011 in text.md
- type: camera lens
- elements: 5
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens assembly". It
has 5 elements with spherical surfaces only. The focal length is 2.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.289 | 0.283 | 1.55 / 56.1 | element 1, conic |
| 2 | 9.5185 | 0.7513 | air | conic |
| 3 | infinity | 0.0965 | air | stop in the patent, stop |
| 4 | 3.3731 | 0.5746 | 1.55 / 56.1 | 3 in the patent, element 2, conic |
| 5 | -3.872 | 0.2095 | air | 4 in the patent, conic |
| 6 | 2.1206 | 0.2607 | 1.67 / 20.3 | 5 in the patent, element 3, conic |
| 7 | 2.0833 | 0.2011 | air | 6 in the patent, conic |
| 8 | 100 | 1.2697 | 1.55 / 56.1 | 7 in the patent, element 4, conic |
| 9 | -0.943 | 0.028 | air | 8 in the patent, conic |
| 10 | 4.8533 | 0.6908 | 1.67 / 20.3 | 9 in the patent, element 5, conic |
| 11 | 0.8332 | 0.4774 | air | 10 in the patent, conic |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.1249 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -77.9496 |
| 2 | -71.1466 |
| 4 | -23.8633 |
| 5 | 19.3888 |
| 6 | -2.8034 |
| 7 | -3.3657 |
| 8 | -99 |
| 9 | -1.1647 |
| 10 | -19.6386 |
| 11 | -3.8583 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.7 | mm | 0.0856 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 99 | mm | 0.792 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
