# Camera lens, 3 elements, 25 mm

- lens: US12681266B2/table-9
- source: US12681266B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 3 elements and 4 aspheric surfaces. The focal length is 25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 6.843 | 2.646 | 1.459 / 90.2 | element 1 |
| 3 | -82.1055 | 3.752 | air |  |
| 4 | -4.9166 | 1.155 | 1.639 / 23.5 | element 2, asphere |
| 5 | -49.5389 | 0.343 | air | asphere |
| 6 | 112.7187 | 1.323 | 1.661 / 20.4 | element 3, asphere |
| 7 | -11.2769 | 0.575 | air | asphere |
| 8 | infinity | 0.21 | 1.518 / 64.2 |  |
| 9 | infinity | 14.496 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 2.139 | 4.117E-03 | 2.203E-04 | 4.423E-05 | -1.226E-06 | -3.83E-07 | 1.32E-07 | 2.687E-08 |
| 5 | 0 | -2.629E-04 | -1.703E-05 | 1.888E-05 | 1.99E-06 | 1.631E-07 | 1.137E-07 | 7.319E-08 |
| 6 | 0 | 8.107E-04 | 1.663E-04 | -1.091E-04 | 3.54E-05 | -4.746E-06 | 8.162E-07 | -3.187E-09 |
| 7 | -19.3 | 3.976E-04 | 2.564E-04 | -8.718E-05 | 2.624E-05 | -4.965E-06 | 7.533E-07 | -3.884E-08 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -1.996E-09 | 4.672E-10 |
| 5 | 0 | 0 |
| 6 | -2.132E-09 | -8.327E-11 |
| 7 | 1.293E-10 | 4.167E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.891 | mm | 0.111 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.629 | mm | 0.069 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.575 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 15.281 | mm | 0.0611 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.9 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
