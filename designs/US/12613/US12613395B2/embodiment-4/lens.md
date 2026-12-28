# Wide-angle lens, 6 elements, 3.62 mm, f/1.73

- lens: US12613395B2/embodiment-4
- source: US12613395B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 1.73
- half_field_deg: 64.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 3.62 mm at f/1.73, with
a half field of 64.9 degrees.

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
- Half field: 64.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4189 | 0.7 | 1.619 / 63.9 | element 1, asphere |
| 2 | 3.5071 | 3.62 | air | asphere |
| 3 | -25.1389 | 0.7 | 1.619 / 63.9 | element 2, asphere |
| 4 | 13.1452 | 1.182 | air | asphere |
| 5 | -507.6142 | 3.52 | 1.822 / 24 | element 3, asphere |
| 6 | 227.3132 | 1 | air | asphere |
| 7 | infinity | -0.158 | air | stop |
| 8 | 29.0259 | 2.423 | 1.619 / 63.9 | element 4, asphere |
| 9 | -6.3828 | 1.624 | air | asphere |
| 10 | infinity | 1.611 | air |  |
| 11 | 6.0369 | 3.726 | 1.619 / 63.9 | element 5, asphere |
| 12 | -5.6688 | 0.107 | air | asphere |
| 13 | -5.0527 | 0.781 | 1.822 / 24 | element 6, asphere |
| 14 | -33.0945 | 1.394 | air | asphere |
| 15 | infinity | 0.9 | 1.517 / 64.2 |  |
| 16 | infinity | 3.471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.883976 | 4.18825E-04 | -2.25991E-05 | 4.45628E-07 | -5.72177E-09 | 4.12846E-11 |
| 2 | -0.924268 | 2.10024E-03 | 5.24029E-05 | -4.89701E-07 | 1.20714E-07 | -7.21376E-09 |
| 3 | -49.9115 | 1.54745E-03 | -1.53464E-04 | 2.00724E-05 | -8.34355E-07 | 8.15067E-09 |
| 4 | 2.96739 | 5.78138E-03 | -2.73008E-04 | 4.99801E-05 | -3.58594E-06 | 3.38399E-07 |
| 5 | 99 | 3.04818E-03 | -1.94138E-04 | -3.08655E-06 | 1.46436E-06 | -7.62976E-08 |
| 6 | -99 | 5.5056E-03 | -2.17785E-04 | -1.67197E-06 | 2.49895E-07 | -1.96984E-09 |
| 8 | -46.8655 | 3.7368E-03 | -3.15696E-04 | 1.68184E-05 | -7.53809E-07 | 2.52131E-08 |
| 9 | 0.231215 | -7.34828E-04 | -1.09412E-05 | 4.5111E-06 | -4.97327E-07 | 2.22443E-08 |
| 11 | -0.744228 | -2.03196E-04 | 2.68268E-05 | -4.13167E-07 | -1.29408E-08 | -1.05439E-09 |
| 12 | -1.22812 | -2.13772E-03 | 4.70569E-04 | -3.50695E-05 | 1.39192E-06 | -2.1158E-08 |
| 13 | -1.10639 | 1.58994E-03 | -1.21147E-05 | -3.19657E-06 | 4.98654E-07 | -1.19867E-08 |
| 14 | -25.3506 | 4.52E-03 | -2.97708E-04 | 1.83828E-05 | -4.31454E-07 | 9.76729E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.47 | mm | 0.0678 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.85 | mm | 0.111 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -190.67 | mm | 1.53 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.68 | mm | 0.0694 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.35 | mm | 0.0588 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
