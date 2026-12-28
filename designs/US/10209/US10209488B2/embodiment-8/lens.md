# Wide-angle lens, 5 elements, 2.17 mm, f/2.45

- lens: US10209488B2/embodiment-8
- source: US10209488B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.17
- f_number: 2.45
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.17 mm at f/2.45, with a half field of 62.5 degrees.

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
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.331 | 0.3 | 1.545 / 56.1 | element 1, asphere |
| 2 | -37.021 | 0.7 | air | asphere |
| 3 | infinity | -0.008 | air | stop |
| 4 | 3.798 | 0.898 | 1.545 / 56.1 | element 2, asphere |
| 5 | -1.146 | 0.036 | air | asphere |
| 6 | 2.973 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.457 | 0.513 | air | asphere |
| 8 | -2.382 | 0.773 | 1.545 / 56.1 | element 4, asphere |
| 9 | -0.988 | 0.258 | air | asphere |
| 10 | 1.748 | 0.432 | 1.639 / 23.3 | element 5, asphere |
| 11 | 0.764 | 0.5 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.6653 | 3.6243E-01 | -2.842E-01 | 1.8677E-01 | -7.0018E-02 | 1.0495E-02 | -3.3501E-04 | 0 |
| 2 | 90 | 4.6556E-01 | -2.2144E-01 | 1.9512E-01 | -2.9218E-01 | 7.473E-01 | -4.8545E-01 | 0 |
| 4 | -75.19 | 1.799E-01 | -7.3281E-01 | 2.7465E+00 | -8.4167E+00 | 9.8899E+00 | 0 | 0 |
| 5 | -0.94879 | 1.728E-01 | -1.0341E+00 | 2.7356E+00 | -3.9844E+00 | 2.0459E+00 | 0 | 0 |
| 6 | 3.0239 | -1.4209E-01 | -4.1427E-01 | 1.1896E+00 | -1.6041E+00 | 7.9936E-01 | -9.1431E-02 | 0 |
| 7 | -1.4405 | -2.4127E-01 | 1.8456E-01 | -2.2518E-02 | -1.4606E-01 | 1.2879E-01 | -3.4776E-02 | 0 |
| 8 | 1.5227 | 1.0788E-01 | -1.7473E-01 | 7.9038E-02 | 2.8166E-01 | -3.6692E-01 | 1.7613E-01 | -3.2113E-02 |
| 9 | -1.0947 | 5.8613E-02 | -1.06E-01 | 1.4279E-01 | -2.287E-01 | 2.365E-01 | -1.0506E-01 | 1.6393E-02 |
| 10 | -18.415 | -2.2484E-01 | 4.311E-02 | 1.7743E-02 | -1.3734E-02 | 4.4474E-03 | -7.2256E-04 | 4.6312E-05 |
| 11 | -4.5394 | -1.532E-01 | 8.0592E-02 | -2.9375E-02 | 6.5168E-03 | -8.2558E-04 | 4.9261E-05 | -6.8728E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.17 | mm | 0.00868 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.63 | mm | 0.037 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.56 | mm | 0.0205 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
