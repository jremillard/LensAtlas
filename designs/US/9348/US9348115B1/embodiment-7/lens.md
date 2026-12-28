# Wide-angle lens, 5 elements, 1.52 mm, f/2.4

- lens: US9348115B1/embodiment-7
- source: US9348115B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.52
- f_number: 2.4
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.52 mm at f/2.4, with a half field of 80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.681 | 0.8 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.253 | 2.229 | air | asphere |
| 3 | -3.94 | 2.548 | 1.639 / 23.5 | element 2, asphere |
| 4 | -2.739 | 1.419 | air | asphere |
| 5 | infinity | -0.04 | air | stop |
| 6 | 2.821 | 1.001 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.698 | 0.16 | air | asphere |
| 8 | -0.792 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.215 | 0.055 | air | asphere |
| 10 | 2.123 | 1.085 | 1.544 / 55.9 | element 5, asphere |
| 11 | -77.793 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.711 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 91.926 | 3.1941E-03 | -3.306E-04 | 1.3651E-05 | -2.1569E-07 |
| 2 | -0.11077 | 4.4778E-03 | -2.4932E-04 | 2.423E-04 | -4.8345E-05 |
| 3 | -0.10503 | 1.7355E-03 | 7.9458E-04 | -1.9626E-04 | 7.978E-06 |
| 4 | -5.3489 | -7.3757E-03 | 2.3728E-03 | -5.2718E-04 | 4.8371E-05 |
| 6 | -67.4 | 3.4395E-01 | -8.4455E-01 | 1.308E+00 | -1.1486E+00 |
| 7 | -2.2204 | -2.378E-01 | -9.9843E-02 | 3.201E-01 | -2.587E-01 |
| 8 | -4.7407 | -4.5491E-01 | 8.0954E-01 | -6.9326E-01 | 2.549E-01 |
| 9 | -42.238 | -5.9655E-02 | 4.1883E-01 | -3.1505E-01 | 1.0565E-01 |
| 10 | -5.0168 | -1.4726E-01 | 1.5434E-01 | -9.9062E-02 | 2.5273E-02 |
| 11 | 99 | 6.3499E-03 | -3.0683E-02 | 8.0049E-03 | -2.0742E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.52 | mm | 0.00608 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.7 | mm | 0.0616 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.82 | mm | 0.0306 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
