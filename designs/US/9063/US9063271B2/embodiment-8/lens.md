# Miniature camera lens, 6 elements, 4.89 mm, f/2.2

- lens: US9063271B2/embodiment-8
- source: US9063271B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 2.2
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
and image capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.89 mm
at f/2.2, with a half field of 35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop |
| 2 | 1.988 | 0.784 | 1.535 / 55.7 | element 1, asphere |
| 3 | -12.031 | 0.13 | air | asphere |
| 4 | -3.377 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | -10.348 | 0.492 | air | asphere |
| 6 | -65.745 | 0.37 | 1.583 / 30.2 | element 3, asphere |
| 7 | 16.177 | 0.354 | air | asphere |
| 8 | -2.672 | 0.38 | 1.64 / 23.3 | element 4, asphere |
| 9 | -4.126 | 0.067 | air | asphere |
| 10 | 6.488 | 0.823 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.796 | 0.53 | air | asphere |
| 12 | -2.069 | 0.4 | 1.514 / 56.8 | element 6, asphere |
| 13 | 4.092 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.083631 | -3.7876E-03 | -9.0175E-03 | 1.09E-02 | -2.2011E-02 | 1.4399E-02 | -6.1283E-03 |
| 3 | 0.53736 | -2.4175E-02 | 1.6716E-02 | -5.2658E-03 | -4.0234E-02 | 3.7227E-02 | -1.1097E-02 |
| 4 | -24.184 | -4.1191E-02 | 1.2219E-01 | -9.7126E-02 | 1.8937E-02 | 2.6001E-02 | -1.0776E-02 |
| 5 | -7.6265 | 1.7301E-02 | 6.2193E-02 | -5.4708E-02 | 2.9173E-02 | -4.6464E-03 | 2.7871E-03 |
| 6 | -1 | -1.75E-01 | -5.8206E-04 | 2.58E-02 | 1.4857E-03 | -2.5756E-02 | 1.5373E-02 |
| 7 | -1 | -9.6377E-02 | -2.2663E-02 | 2.5509E-02 | -6.2624E-03 | -6.5773E-03 | 3.2612E-03 |
| 8 | 0.67587 | 1.9079E-01 | -1.8315E-01 | 1.3622E-01 | -7.625E-02 | 2.404E-02 | -3.741E-03 |
| 9 | 2.7862 | 7.5666E-02 | -6.5327E-02 | 4.5902E-02 | -2.0679E-02 | 4.6229E-03 | -3.5355E-04 |
| 10 | -1 | -9.7422E-02 | 4.7173E-02 | -1.6939E-02 | 3.2824E-03 | -1.2549E-04 | -3.3269E-05 |
| 11 | -2.4662 | -5.4242E-03 | -6.241E-04 | 9.6923E-03 | -4.3094E-03 | 7.5895E-04 | -5.2349E-05 |
| 12 | -5.8119 | -1.9569E-02 | 7.7645E-03 | -9.1587E-04 | 9.3096E-06 | 4.7532E-06 | -2.0637E-07 |
| 13 | -6.4677 | -2.8542E-02 | 4.8703E-03 | -7.6847E-04 | 7.5877E-05 | -5.0297E-06 | 1.5033E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.25 | mm | 0.026 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.95 | mm | 0.0636 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.22 | mm | 0.178 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.2 | mm | 0.106 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
