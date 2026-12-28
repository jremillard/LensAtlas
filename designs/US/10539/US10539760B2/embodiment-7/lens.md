# Wide-angle lens, 6 elements, 3.63 mm, f/1.55

- lens: US10539760B2/embodiment-7
- source: US10539760B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 1.55
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length
is 3.63 mm at f/1.55, with a half field of 80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.088 | 1.219 | 1.804 / 46.5 | element 1 |
| 2 | 4.463 | 3.489 | air |  |
| 3 | -6.244 | 1.515 | 1.671 / 19.3 | element 2, asphere |
| 4 | 35.545 | 0.316 | air | asphere |
| 5 | 9.876 | 5.007 | 2.001 / 25.5 | element 3 |
| 6 | -9.776 | 1.366 | air |  |
| 7 | infinity | 0.186 | air | stop |
| 8 | 11.402 | 2.159 | 1.534 / 55.9 | element 4, asphere |
| 9 | -3.665 | 0.134 | air | asphere |
| 10 | 63.697 | 1.074 | 1.671 / 19.3 | element 5, asphere |
| 11 | 2.792 | 0.354 | air | asphere |
| 12 | 8.724 | 2.27 | 1.534 / 55.9 | element 6, asphere |
| 13 | -7.533 | 2.964 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.294 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -7.9825 | 1.0212E-03 | -1.1967E-04 | 3.553E-06 | -6.4692E-09 | -7.4412E-23 | -3.8806E-25 |
| 4 | 99 | 5.7961E-03 | -2.3127E-04 | 1.198E-05 | -3.6577E-07 | -7.5383E-23 | -3.8805E-25 |
| 8 | 5.012 | 1.2385E-03 | 2.999E-05 | 7.5525E-06 | -1.3551E-06 | -3.4622E-23 | 0 |
| 9 | -8.7101 | -2.1677E-03 | 2.3223E-04 | -9.6774E-06 | -1.0649E-06 | -3.46E-23 | 0 |
| 10 | -99 | -9.9992E-03 | 5.4213E-04 | -2.4683E-05 | 1.8823E-07 | -3.463E-23 | 0 |
| 11 | -5.0888 | -1.1426E-03 | 1.0695E-04 | -1.6594E-05 | 9.3673E-07 | -3.4632E-23 | 0 |
| 12 | -9.1801 | 6.4625E-03 | -6.1382E-04 | 3.4669E-05 | -9.9471E-07 | -8.0863E-22 | -3.8805E-25 |
| 13 | -7.2755 | 4.9408E-04 | -3.9007E-05 | 3.4697E-05 | -1.7322E-06 | -8.0609E-22 | -3.8805E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.28 | mm | 0.0582 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.8 | mm | 0.0624 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.47 | mm | 0.0438 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.96 | mm | 0.0637 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
