# Camera lens, 9 elements, 14.04 mm

- lens: US12422648B2/example-2
- source: US12422648B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 9
elements and 16 aspheric surfaces. The focal length is 14.04 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.778 | 1.5 | 1.5168 / 64.17 | element 1 |
| 2 | 9.094 | 5.242 | air |  |
| 3 | 101.26 | 1.7 | 1.5365 / 55.91 | element 2, asphere |
| 4 | 119.287 | 0.15 | air | asphere |
| 5 | 10.451 | 2.66 | 1.6397 / 23.53 | element 3, asphere |
| 6 | 8.208 | 1.842 | air | asphere |
| 7 | infinity | -0.107 | air | stop |
| 8 | 29.578 | 4.08 | 1.768 / 49.24 | element 4, asphere |
| 9 | -18.08 | 0.15 | air | asphere |
| 10 | 14.714 | 3.58 | 1.5365 / 55.91 | element 5, asphere |
| 11 | -26.57 | 0.15 | air | asphere |
| 12 | -146.08 | 1.33 | 1.6397 / 23.53 | element 6, asphere |
| 13 | 10.912 | 1.151 | air | asphere |
| 14 | 35.836 | 4.2 | 1.5365 / 55.91 | element 7, asphere |
| 15 | -16.375 | 1.612 | air | asphere |
| 16 | 17.52 | 2.1 | 1.5365 / 55.91 | element 8, asphere |
| 17 | 9.568 | 0.663 | air | asphere |
| 18 | 15.845 | 2.02 | 1.5365 / 55.91 | element 9, asphere |
| 19 | 10.916 | 1 | air | asphere |
| 20 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 21 | infinity | 2.267 | air |  |
| 22 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 23 | infinity | 0.015 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.1384E-04 | -1.5294E-05 | -5.8444E-08 | 2.2541E-09 | 0 | 0 |
| 4 | 0 | 1.3987E-03 | -3.1372E-05 | -2.9836E-07 | 1.2536E-08 | 0 | 0 |
| 5 | 0 | -2.8524E-04 | -2.049E-06 | -4.4052E-07 | 1.4053E-08 | 0 | 0 |
| 6 | 0 | -1.2798E-03 | 3.2463E-05 | -1.2826E-06 | 3.0271E-08 | 0 | 0 |
| 8 | 0 | -2.3005E-05 | 1.7235E-06 | -3.2494E-07 | 9.4242E-09 | 0 | 0 |
| 9 | 0 | 1.0748E-04 | -3.9703E-06 | 9.8215E-09 | 1.1364E-09 | 0 | 0 |
| 10 | 0 | -1.0462E-04 | -5.1941E-06 | 1.1343E-07 | 1.3676E-09 | 0 | 0 |
| 11 | 0 | -7.191E-04 | 2.5495E-05 | -6.9616E-07 | 9.3772E-09 | 0 | 0 |
| 12 | 0 | -4.9578E-04 | 2.5129E-05 | -8.1926E-07 | 8.0481E-09 | 0 | 0 |
| 13 | 0 | -3.7098E-04 | 1.541E-05 | -3.0412E-07 | -4.3545E-11 | 0 | 0 |
| 14 | 0 | -2.4557E-04 | 6.6006E-06 | 3.7419E-07 | -6.9397E-09 | -2.9975E-11 | 0 |
| 15 | 0 | -4.4713E-04 | 2.4257E-05 | -4.3593E-07 | 8.6957E-09 | -8.654E-11 | 0 |
| 16 | 0 | -1.6541E-03 | 2.2847E-05 | -9.2817E-08 | -5.2843E-09 | 6.2342E-11 | 0 |
| 17 | 0 | -1.7574E-03 | 2.025E-05 | -1.7972E-07 | 6.7875E-10 | -1.6113E-12 | 0 |
| 18 | 0 | -1.9079E-03 | 4.0724E-05 | -4.0409E-07 | 1.9935E-09 | -5.5138E-12 | 9.3113E-15 |
| 19 | 0 | -1.9344E-03 | 4.2892E-05 | -6.7719E-07 | 6.6814E-09 | -3.6985E-11 | 7.8129E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.04 | mm | 0.0562 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -28.7362 | mm | 0.23 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1209.1158 | mm | 9.67 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -111.2609 | mm | 0.89 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.175 | mm | 0.121 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.2022 | mm | 0.146 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.8201 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 21.5547 | mm | 0.172 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -43.2837 | mm | 0.346 | printed | TABLE-US-00003 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -76.33 | mm | 0.611 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 5.482 | mm | 0.0219 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 10.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
