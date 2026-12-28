# Wide-angle lens, 4 elements, 0.72 mm, f/2.4

- lens: US8089698B1/embodiment-3
- source: US8089698B1
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.72
- f_number: 2.4
- half_field_deg: 83
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle optical lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 0.72 mm at f/2.4, with a half field
of 83 degrees.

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
- Half field: 83.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.4076 | 1.558 | 1.53 / 55.8 | element 1, asphere |
| 2 | 0.68132 | 1.41 | air | asphere |
| 3 | 1.79211 | 2.5 | 1.634 / 23.8 | element 2, asphere |
| 4 | 8.8106 | 0.244 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | 4.7773 | 0.949 | 1.514 / 56.8 | element 3, asphere |
| 7 | -5.017 | 0.094 | air | asphere |
| 8 | 2.51873 | 1.195 | 1.514 / 56.8 | element 4, asphere |
| 9 | -1.08842 | 0.403 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.14427 | -9.56895E-04 | 1.32728E-05 | 8.29229E-08 | -2.97322E-09 |
| 2 | -0.912973 | -2.68009E-02 | -7.08899E-03 | 1.42594E-03 | -6.8868E-04 |
| 3 | -0.564934 | 1.10884E-02 | -3.9404E-03 | 1.76285E-03 | -1.99072E-04 |
| 4 | 4.95827 | 8.12012E-02 | -1.27056E-02 | -2.00209E-02 | 5.8933E-02 |
| 6 | 2.6803 | -1.43396E-02 | -3.05178E-02 | -1.63667E-02 | 8.72273E-02 |
| 7 | 7.3219 | -1.41009E-01 | -2.08103E-01 | 2.32367E-01 | -9.82784E-02 |
| 8 | -1 | -1.72883E-01 | 3.53527E-02 | -7.07624E-02 | 5.57994E-03 |
| 9 | -0.59529 | 1.96085E-01 | -4.44116E-03 | -4.65379E-02 | 1.39106E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.72 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.36 | mm | 0.0109 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.93 | mm | 0.0394 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
