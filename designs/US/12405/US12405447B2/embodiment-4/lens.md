# Wide-angle lens, 8 elements, 2.4 mm, f/2.05

- lens: US12405447B2/embodiment-4
- source: US12405447B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.05
- half_field_deg: 88.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length
is 2.4 mm at f/2.05, with a half field of 88.1 degrees.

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
- Half field: 88.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.207 | 0.8 | 1.804 / 46.6 | element 1 |
| 2 | 3.1813 | 2.34 | air |  |
| 3 | -4.8365 | 0.894 | 1.544 / 56 | element 2, asphere |
| 4 | -40.2123 | 2.267 | air | asphere |
| 5 | infinity | 0.059 | air | stop |
| 6 | 12.4841 | 1.05 | 1.788 / 47.4 | element 3 |
| 7 | -6.4001 | 0.674 | air |  |
| 8 | -32.7203 | 1.058 | 1.544 / 56 | element 4, asphere |
| 9 | -6.5627 | 0.197 | air | asphere |
| 10 | infinity | -0.097 | air |  |
| 11 | 5.7679 | 1.78 | 1.804 / 46.6 | element 5 |
| 12 | -5.7679 | 0.005 | 1.55 / 43.9 | element 6 |
| 13 | -5.7679 | 0.6 | 1.923 / 18.9 | element 7 |
| 14 | 4.6943 | 0.32 | air |  |
| 15 | 5.8014 | 1.178 | 1.544 / 56 | element 8, asphere |
| 16 | -29.3593 | 1.5 | air | asphere |
| 17 | infinity | 0.7 | 1.516 / 64.1 |  |
| 18 | infinity | 0.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.0646676 | 2.05475E-02 | -2.00241E-03 | 1.68182E-04 | -1.00741E-05 | 2.90778E-07 |
| 4 | -89.8925 | 2.79969E-02 | -5.42495E-04 | 2.54382E-04 | 4.39808E-06 | 4.83841E-06 |
| 8 | 0 | 5.43235E-03 | 1.06867E-03 | -5.46384E-05 | 5.40009E-07 | 0 |
| 9 | 0 | 5.38514E-03 | 1.07361E-03 | 4.06073E-05 | -9.44602E-07 | 0 |
| 15 | 0.665972 | -5.50195E-03 | 6.25615E-04 | -5.17976E-05 | 6.30927E-06 | -5.2391E-07 |
| 16 | -74.4391 | -1.87932E-03 | 3.75433E-04 | -5.12606E-06 | 5.52829E-06 | -5.12958E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.57 | mm | 0.0446 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.2 | mm | 0.0816 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.88 | mm | 0.119 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.73 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 9.01 | mm | 0.0721 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
