# Wide-angle lens, 6 elements, 1.3 mm, f/2.2

- lens: US9952410B2/embodiment-2
- source: US9952410B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
- f_number: 2.2
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.3 mm at f/2.2, with a half field of 98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.616 | 0.619 | 1.535 / 55.8 | element 1, asphere |
| 2 | 2.456 | 2.125 | air | asphere |
| 3 | -1.596 | 1.069 | 1.544 / 56 | element 2, asphere |
| 4 | -2.173 | 0.655 | air | asphere |
| 5 | infinity | 0.054 | air | stop |
| 6 | 2.35 | 0.639 | 1.535 / 55.8 | element 3, asphere |
| 7 | -1.432 | 0.218 | air | asphere |
| 8 | -2.05 | 0.967 | 1.535 / 55.8 | element 4, asphere |
| 9 | -0.68 | 0.156 | air | asphere |
| 10 | -0.528 | 0.3 | 1.639 / 23.5 | element 5, asphere |
| 11 | -4.884 | 0.05 | air | asphere |
| 12 | -5.85 | 1.139 | 1.544 / 56 | element 6, asphere |
| 13 | -0.803 | 0.052 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.656 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.48872 | 1.2584E-03 | -9.1576E-05 | 0 | 0 | 0 | 0 |
| 2 | 0.41572 | -5.8749E-03 | 2.7724E-03 | 0 | 0 | 0 | 0 |
| 3 | -0.86027 | 4.4495E-02 | 4.6145E-03 | -2.4046E-03 | -1.1564E-04 | 0 | 0 |
| 4 | -1.5523 | 8.3941E-02 | -2.5457E-02 | 4.0628E-02 | -2.0448E-02 | 0 | 0 |
| 6 | -19.96 | 2.5185E-01 | -5.4369E-01 | 1.5069E+00 | -4.0096E+00 | 3.1105E+00 | 0 |
| 7 | -4.4924 | 6.6536E-02 | -6.8321E-01 | 1.4822E+00 | -2.9408E+00 | 1.7176E+00 | 0 |
| 8 | -5.7045 | 1.7037E-01 | -5.9222E-01 | -3.9692E-02 | 1.7446E-03 | 0 | 0 |
| 9 | -1.6796 | 4.3304E-01 | -5.6695E-01 | -3.1208E-01 | 9.6137E-01 | -4.9276E-01 | 0 |
| 10 | -1.1768 | 4.8987E-01 | -4.5409E-01 | 3.3865E-01 | -1.4937E-01 | 0 | 0 |
| 11 | 4.334 | -2.2273E-01 | 6.746E-01 | -5.4249E-01 | 1.7902E-01 | -1.9459E-02 | 0 |
| 12 | 6.0663 | 1.4113E-01 | 6.3765E-02 | -8.9602E-02 | 3.7543E-02 | -5.3096E-03 | -1.1216E-04 |
| 13 | -1.8537 | 1.5232E-01 | 8.3775E-02 | -2.2716E-01 | 1.7964E-01 | -5.6933E-02 | 6.1534E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.65 | mm | 0.0532 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -31.92 | mm | 0.255 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.95 | mm | 0.0076 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
