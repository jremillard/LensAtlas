# Wide-angle lens, 7 elements, 1.05 mm, f/2

- lens: US9823445B2/embodiment-1
- source: US9823445B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.05
- f_number: 2
- half_field_deg: 96.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing unit and electronic device". It has 7 elements and 10 aspheric surfaces. The focal
length is 1.05 mm at f/2, with a half field of 96.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 96.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.03 | 1.05 | 1.589 / 61.3 | element 1 |
| 2 | 2.93 | 1.734 | air |  |
| 3 | 19.129 | 0.7 | 1.535 / 55.8 | element 2, asphere |
| 4 | 1.301 | 1.169 | air | asphere |
| 5 | -2.421 | 0.65 | 1.535 / 55.8 | element 3, asphere |
| 6 | 16.459 | 0.095 | air | asphere |
| 7 | 2.189 | 1.191 | 1.583 / 30.2 | element 4, asphere |
| 8 | -2.404 | -0.029 | air | asphere |
| 9 | infinity | 0.15 | air | stop |
| 10 | 2.672 | 0.831 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.56 | 0.01 | 1.514 / 38.8 | element 6, asphere |
| 12 | 0.523 | 2.16 | 1.535 / 55.8 | element 7, asphere |
| 13 | -2.045 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -83.083 | -2.271E-04 | 8.8119E-04 | 0 | 0 | 0 |
| 4 | -0.0975 | -4.5986E-02 | -1.6728E-02 | 0 | 0 | 0 |
| 5 | -7.9548 | -1.8914E-01 | 5.2716E-02 | 0 | 0 | 0 |
| 6 | -25.526 | -1.3362E-01 | 4.651E-02 | 0 | 0 | 0 |
| 7 | -0.87862 | -3.6003E-02 | 1.0795E-02 | 0 | 0 | 0 |
| 8 | -9.3984 | -7.0989E-03 | -3.9076E-03 | 0 | 0 | 0 |
| 10 | -0.47899 | -2.3832E-02 | -5.4666E-03 | 0 | 0 | 0 |
| 11 | -0.8659 | -5.6676E-01 | 8.2305E-01 | -9.7455E-01 | 6.0386E-01 | -1.5448E-01 |
| 12 | -1.1602 | -1.023E+00 | 3.1383E+00 | -4.3462E+00 | 2.8781E+00 | -7.3838E-01 |
| 13 | -11.732 | -1.1066E-01 | 1.144E-01 | -7.2163E-02 | 2.4733E-02 | -3.7985E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.05 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.67 | mm | 0.0534 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.65 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.31 | mm | 0.0105 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
