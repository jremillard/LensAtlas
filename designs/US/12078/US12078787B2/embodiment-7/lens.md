# Telephoto lens, 5 elements, 22.75 mm, f/3.06

- lens: US12078787B2/embodiment-7
- source: US12078787B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.75
- f_number: 3.06
- half_field_deg: 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 22.75 mm at
f/3.06, with a half field of 8.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.825 | 1.9 | 1.545 / 56.1 | element 1, asphere |
| 2 | 71.344 | 0.21 | air | asphere |
| 3 | infinity | -0.16 | air | stop |
| 4 | 10.333 | 1.077 | 1.544 / 56 | element 2, asphere |
| 5 | 27.353 | 0.05 | air | asphere |
| 6 | 9.672 | 1.071 | 1.639 / 23.5 | element 3, asphere |
| 7 | 4.241 | 1.025 | air | asphere |
| 8 | infinity | 1.123 | air |  |
| 9 | -3.628 | 1.35 | 1.544 / 56 | element 4, asphere |
| 10 | -3.931 | 0.445 | air | asphere |
| 11 | 24.413 | 1.1 | 1.66 / 20.4 | element 5, asphere |
| 12 | 33.597 | 13 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 1.563 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.38807 | -8.5438E-05 | 4.3121E-05 | -4.8752E-06 | 3.1831E-07 | -1.1102E-08 | 2.9778E-10 |
| 2 | 0 | -1.5856E-04 | 2.3726E-04 | -4.021E-05 | 3.0563E-06 | -1.0675E-07 | 1.6054E-09 |
| 4 | 0 | -5.1948E-04 | 3.9923E-06 | 2.3191E-05 | -4.3309E-06 | 2.9184E-07 | -7.6636E-09 |
| 5 | 0 | -1.9101E-03 | 5.42E-04 | -7.7373E-05 | 5.397E-06 | -1.8205E-07 | 1.1361E-09 |
| 6 | 0 | -1.5774E-03 | 6.7426E-04 | -1.6814E-04 | 1.8154E-05 | -8.6942E-07 | 1.4353E-08 |
| 7 | 0 | -5.7337E-04 | -5.6173E-05 | -7.694E-05 | 1.0757E-05 | -3.2489E-07 | -1.1529E-08 |
| 9 | 0 | 7.5788E-03 | -4.4558E-04 | 1.2394E-04 | -1.8523E-05 | 1.4494E-06 | -3.612E-08 |
| 10 | -2.5247 | -7.0393E-05 | 8.2043E-05 | 2.3272E-05 | -6.8246E-06 | 5.5045E-07 | -1.2509E-08 |
| 11 | 0 | -3.9724E-03 | 4.6314E-04 | -3.5766E-05 | -2.4604E-06 | 4.3558E-07 | -1.4855E-08 |
| 12 | 0 | -4.6918E-03 | 4.8562E-04 | -4.7434E-05 | 1.5377E-06 | 5.501E-08 | -3.4205E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.75 | mm | 0.091 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.96 | mm | 0.128 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 29.86 | mm | 0.239 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.81 | mm | 0.102 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 152.34 | mm | 1.22 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 129.16 | mm | 1.03 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
