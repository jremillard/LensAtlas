# Telephoto lens, 5 elements, 22.65 mm, f/2.9

- lens: US12078787B2/embodiment-2
- source: US12078787B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.65
- f_number: 2.9
- half_field_deg: 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 22.65 mm at
f/2.9, with a half field of 8.8 degrees.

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
- Half field: 8.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.931 | 2.1 | 1.545 / 56.1 | element 1, asphere |
| 2 | -49.501 | 0.08 | air | asphere |
| 3 | 29.237 | 1.14 | 1.544 / 56 | element 2, asphere |
| 4 | 5532.41 | 0.061 | air | asphere |
| 5 | 13.387 | 2.04 | 1.669 / 19.5 | element 3, asphere |
| 6 | 5.75 | 0.63 | air | asphere |
| 7 | infinity | 1.346 | air | stop |
| 8 | -3.461 | 1.423 | 1.544 / 56 | element 4, asphere |
| 9 | -3.696 | 0.1 | air | asphere |
| 10 | 15.929 | 1.011 | 1.679 / 18.4 | element 5, asphere |
| 11 | 17.906 | 12.644 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 2.148 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.71433 | -7.3747E-05 | 1.522E-05 | 4.6101E-07 | -3.1339E-08 | -2.824E-09 | 1.5785E-10 |
| 2 | 50 | -1.5804E-03 | 5.5376E-04 | -6.9842E-05 | 4.0945E-06 | -1.1814E-07 | 1.4708E-09 |
| 3 | -14.552 | -8.5282E-04 | 3.9773E-04 | -4.6094E-05 | 1.3853E-06 | 1.9122E-08 | -1.0083E-09 |
| 4 | 99 | 7.863E-04 | -5.6984E-05 | 2.0659E-05 | -4.0364E-06 | 2.5206E-07 | -5.2301E-09 |
| 5 | -36.695 | -2.809E-04 | 3.2569E-05 | -4.5307E-07 | -2.4342E-06 | 2.3804E-07 | -6.7003E-09 |
| 6 | -1.5332 | -3.2375E-03 | 3.1821E-04 | -5.3124E-05 | -1.3794E-06 | 6.1168E-07 | -2.7793E-08 |
| 8 | -0.052879 | 8.5702E-03 | -9.6858E-05 | -6.275E-06 | -4.3138E-06 | 8.6704E-07 | -3.2439E-08 |
| 9 | -2.5255 | 6.0099E-04 | 2.7421E-04 | -6.0222E-05 | 3.8035E-06 | -4.7167E-08 | -2.4646E-09 |
| 10 | 6.294 | -6.0479E-03 | 6.1628E-04 | -5.619E-05 | 5.8305E-07 | 2.2792E-08 | 1.5383E-09 |
| 11 | -21.745 | -6.8521E-03 | 8.1173E-04 | -6.7211E-05 | 1.0914E-06 | 1.1745E-07 | -4.3611E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.65 | mm | 0.0906 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.63 | mm | 0.133 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 54.02 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.87 | mm | 0.135 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 88.21 | mm | 0.706 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 176.02 | mm | 1.41 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
