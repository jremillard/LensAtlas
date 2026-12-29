# Camera lens, 4 elements, 27.2 mm

- lens: US12681266B2/table-1
- source: US12681266B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 4 elements and 6 aspheric surfaces. The focal length is 27.2 mm.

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
| 2 | 5.5081 | 2.005 | 1.497 / 81.6 | element 1 |
| 3 | -310.228 | 2.985 | air |  |
| 4 | -5.5588 | 0.89 | 1.639 / 23.5 | element 2, asphere |
| 5 | 6.9643 | 0.64 | air | asphere |
| 6 | 11.5227 | 0.97 | 1.661 / 20.4 | element 3, asphere |
| 7 | -11.337 | 0.394 | air | asphere |
| 8 | 13.3793 | 0.75 | 1.544 / 56 | element 4, asphere |
| 9 | 11.8607 | 5 | air | asphere |
| 10 | infinity | 0.21 | 1.518 / 64.2 |  |
| 11 | infinity | 10.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.9528 | 3.277E-04 | 1.257E-04 | 1.648E-05 | -1.073E-05 | 1.437E-06 | 0 | 0 |
| 5 | -3.1 | 1.95E-04 | 7.398E-04 | -1.509E-04 | 4.045E-06 | 4.971E-06 | -4.709E-07 | 5.484E-08 |
| 6 | 0 | -1.157E-03 | 1.511E-03 | -8.219E-04 | 3.815E-04 | -1.246E-04 | 2.304E-05 | -1.198E-06 |
| 7 | 0 | -1.357E-03 | 7.943E-04 | -5.222E-04 | 3.042E-04 | -1.192E-04 | 2.593E-05 | -1.968E-06 |
| 8 | 0.4005 | -3.3E-03 | -6.406E-04 | 2.869E-05 | 5.377E-06 | 3.333E-06 | -7.272E-07 | -2.002E-07 |
| 9 | 0.7832 | -1.519E-03 | -4.171E-04 | -2.19E-04 | 1.371E-04 | -2.483E-05 | -6.995E-07 | 3.776E-07 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | -1.72E-07 | 1.959E-08 |
| 7 | -1.401E-07 | 2.531E-08 |
| 8 | 1.31E-07 | -1.54E-08 |
| 9 | 1.273E-07 | -2.443E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.2 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.912 | mm | 0.0873 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.707 | mm | 0.0377 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.794 | mm | 0.0704 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 10.289 | mm | 0.0412 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.9 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
