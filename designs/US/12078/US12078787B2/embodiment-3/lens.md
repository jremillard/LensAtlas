# Telephoto lens, 5 elements, 21.26 mm, f/3.05

- lens: US12078787B2/embodiment-3
- source: US12078787B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.26
- f_number: 3.05
- half_field_deg: 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 21.26 mm at
f/3.05, with a half field of 9.4 degrees.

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
- Half field: 9.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.105 | 0.952 | 1.545 / 56.1 | element 1, asphere |
| 2 | -35.863 | 0.08 | air | asphere |
| 3 | 9.675 | 1.051 | 1.544 / 56 | element 2, asphere |
| 4 | -24.238 | 0.03 | air | asphere |
| 5 | infinity | 0.272 | air | stop |
| 6 | -27.457 | 1.516 | 1.566 / 37.4 | element 3, asphere |
| 7 | 4.883 | 2 | air | asphere |
| 8 | -4.475 | 1.049 | 1.566 / 37.4 | element 4, asphere |
| 9 | -3.202 | 0.327 | air | asphere |
| 10 | -59.329 | 2.1 | 1.686 / 18.4 | element 5, asphere |
| 11 | 40.205 | 12 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.809 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.2743 | -4.931E-04 | 1.2912E-04 | -2.122E-05 | 1.5949E-06 | -5.5157E-08 | 1.1914E-09 |
| 2 | 50 | -1.6722E-04 | 2.0184E-05 | -9.3803E-06 | 1.1614E-06 | -4.9532E-08 | 1.1524E-09 |
| 3 | -7.5906 | 3.0743E-04 | -1.3268E-04 | 3.5373E-05 | -3.9217E-06 | 1.8524E-07 | -4.7763E-09 |
| 4 | -12.524 | -3.4351E-03 | 1.4005E-03 | -2.1514E-04 | 1.5822E-05 | -5.9594E-07 | 8.4187E-09 |
| 6 | 46.676 | -3.4842E-03 | 1.6773E-03 | -3.5944E-04 | 3.7255E-05 | -1.8881E-06 | 3.7745E-08 |
| 7 | -0.52456 | -2.5944E-04 | -3.095E-05 | -1.0988E-04 | 2.1685E-05 | -1.278E-06 | 1.871E-08 |
| 8 | -0.12527 | 8.8542E-03 | -5.2381E-04 | 1.0249E-04 | -1.6088E-05 | 1.4271E-06 | -4.6454E-08 |
| 9 | -2.2704 | 2.1992E-03 | -3.7652E-04 | 8.138E-05 | -1.4495E-05 | 1.1112E-06 | -2.974E-08 |
| 10 | -50 | -7.732E-04 | -1.2503E-04 | 2.0203E-05 | -8.8079E-06 | 9.5863E-07 | -3.3054E-08 |
| 11 | 92.549 | -4.2763E-03 | 4.9828E-04 | -7.07E-05 | 5.5635E-06 | -2.1361E-07 | 2.8652E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.26 | mm | 0.085 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.7 | mm | 0.15 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.85 | mm | 0.103 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.2 | mm | 0.0576 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.32 | mm | 0.123 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -34.63 | mm | 0.277 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
