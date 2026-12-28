# Wide-angle lens, 10 elements, 6.04 mm, f/1.57

- lens: US12210139B2/embodiment-1
- source: US12210139B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.04
- f_number: 1.57
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system and
image capturing unit". It has 10 elements and 4 aspheric surfaces. The focal length is 6.04 mm at
f/1.57, with a half field of 52.5 degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.1884 | 0.7 | 1.693 / 53.2 | element 1, asphere |
| 2 | 5.3131 | 1.604 | air | asphere |
| 3 | 155.6026 | 2.949 | 1.923 / 18.9 | element 2 |
| 4 | -21.6124 | -0.089 | air |  |
| 5 | infinity | 0.492 | air | stop |
| 6 | -7.6921 | 1.2 | 1.834 / 37.2 | element 3 |
| 7 | 13.5364 | 0.005 | 1.514 / 38.8 | element 4 |
| 8 | 13.5364 | 3.607 | 1.729 / 54.7 | element 5 |
| 9 | -7.9517 | 0.863 | air |  |
| 10 | infinity | -0.763 | air |  |
| 11 | 14.3764 | 4.244 | 1.693 / 53.2 | element 6, asphere |
| 12 | -9.7114 | 0.1 | air | asphere |
| 13 | 31.9435 | 3.27 | 1.729 / 54.7 | element 7 |
| 14 | -10.4071 | 0.005 | 1.514 / 38.8 | element 8 |
| 15 | -10.4071 | 0.7 | 1.785 / 25.7 | element 9 |
| 16 | 8.5669 | 2.806 | air |  |
| 17 | 10.8846 | 5.149 | 1.729 / 54.7 | element 10 |
| 18 | 67.0942 | 1.5 | air |  |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 0.536 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -18.7029 | 1.95341E-03 | -1.56216E-04 | 7.99575E-06 | -1.97156E-07 | 1.67758E-09 |
| 2 | -1.0592 | 3.76529E-03 | -1.80436E-06 | -8.39719E-06 | 1.27215E-06 | 1.10073E-08 |
| 11 | 1.79495 | -3.00656E-04 | 2.48135E-06 | -1.14612E-07 | 2.64634E-09 | -1.19775E-11 |
| 12 | 0.168125 | 1.73935E-04 | 1.03669E-06 | 5.79044E-08 | -2.28915E-09 | 5.09656E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.04 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.72 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.73 | mm | 0.166 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.39 | mm | 0.0591 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.01 | mm | 0.0721 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 11.13 | mm | 0.089 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.89 | mm | 0.0471 | printed | TABLE-US-00001 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 17.16 | mm | 0.137 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
