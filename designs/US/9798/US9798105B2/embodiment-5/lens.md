# Wide-angle lens, 4 elements, 1.54 mm, f/2.7

- lens: US9798105B2/embodiment-5
- source: US9798105B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.54
- f_number: 2.7
- half_field_deg: 64
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.54 mm at f/2.7, with a half field of 64 degrees.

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
- Half field: 64.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.462 | 2.322 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.447 | 3.077 | air | asphere |
| 3 | -6.024 | 2.3 | 1.66 / 20.4 | element 2, asphere |
| 4 | 10.255 | 0.054 | air | asphere |
| 5 | infinity | 0.181 | air | stop |
| 6 | 1.437 | 1.236 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.16 | 0.131 | air | asphere |
| 8 | 139.354 | 0.438 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.62 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.25 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -99 | 1.3691E-02 | -7.1669E-04 | 1.4549E-05 | -8.7905E-08 | 0 |
| 2 | -15.373 | 1.215E-01 | -1.4282E-02 | 6.0079E-04 | 0 | 0 |
| 3 | -1 | -2.9611E-02 | -2.1722E-03 | 4.817E-03 | -9.3341E-04 | 0 |
| 4 | 50 | -1.5214E-01 | 2.1564E-01 | -1.2576E-01 | 9.1042E-03 | 0 |
| 6 | -3.005 | -9.4133E-02 | 9.3188E-02 | -8.7724E-02 | 0 | 0 |
| 7 | -1.6778 | 1.7812E-02 | -1.4595E-01 | 1.3354E-01 | -5.9867E-02 | 0 |
| 8 | 1.9139 | -1.4161E-01 | -3.2957E-02 | 1.0639E-01 | -4.1755E-02 | 6.8161E-03 |
| 9 | -4.9937 | -8.613E-02 | 7.4401E-02 | -2.0314E-02 | 8.6216E-03 | -1.4211E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.54 | mm | 0.00616 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
