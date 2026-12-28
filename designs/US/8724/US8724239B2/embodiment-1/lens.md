# Wide-angle lens, 3 elements, 0.81 mm, f/2.8

- lens: US8724239B2/embodiment-1
- source: US8724239B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.81
- f_number: 2.8
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd from the patent "Optical lens system for image
taking". It has 3 elements and 6 aspheric surfaces. The focal length is 0.81 mm at f/2.8, with a
half field of 59 degrees.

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
- Half field: 59.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.944183 | 0.293 | 1.514 / 56.8 | element 1, asphere |
| 2 | 0.69278 | 0.581 | air | asphere |
| 3 | infinity | 0.006 | air | stop |
| 4 | 0.854134 | 0.655 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.356819 | 0.05 | air | asphere |
| 6 | -2.522965 | 0.241 | 1.64 / 23.3 | element 3, asphere |
| 7 | 0.882321 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 1.35508E+00 | -2.86236E+00 | 2.5078E+00 | -8.56647E-01 | 4.15395E-03 |
| 2 | -0.925581 | 2.91498E+00 | 1.46817E+01 | -1.32905E+02 | 3.36684E+02 | 0 |
| 4 | -45.2339 | 6.46404E+00 | -1.19651E+02 | 1.09178E+03 | -4.76085E+03 | 0 |
| 5 | -0.842169 | 2.33769E+00 | -2.43319E+01 | 1.34579E+02 | -3.98538E+02 | 0 |
| 6 | -0.343133 | -1.46792E+00 | -2.02612E+01 | 9.77869E+01 | -3.01488E+02 | -4.88777E+01 |
| 7 | -0.761622 | -3.23715E+00 | 6.8596E+00 | -1.25594E+01 | 1.02487E+01 | 6.34447E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.81 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.57 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.99 | mm | 0.00792 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
