# Miniature camera lens, 6 elements, 3.33 mm, f/2.9

- lens: US9417434B1/embodiment-1
- source: US9417434B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.9
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.33 mm at f/2.9, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.037 | air | stop |
| 2 | 1.298 | 0.429 | 1.544 / 55.9 | element 1, asphere |
| 3 | 10.047 | 0.186 | air | asphere |
| 4 | 8.553 | 0.249 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.343 | 0.272 | air | asphere |
| 6 | 2.029 | 0.407 | 1.544 / 55.9 | element 3, asphere |
| 7 | 8.454 | 0.324 | air | asphere |
| 8 | -0.599 | 0.274 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.671 | 0.081 | air | asphere |
| 10 | 2.714 | 0.594 | 1.65 / 21.4 | element 5, asphere |
| 11 | 1.394 | 0.15 | air | asphere |
| 12 | -3.76 | 0.482 | 1.544 / 55.9 | element 6, asphere |
| 13 | -3.097 | 0.2 | air | asphere |
| 14 | infinity | 0.248 | 1.517 / 64.2 |  |
| 15 | infinity | 0.129 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.23417 | -2.6809E-02 | -8.9153E-02 | -1.1465E-01 | -1.4576E-01 | 1.0344E-01 | -1.1003E+00 |
| 3 | -1 | -1.4039E-01 | -1.1661E-01 | -2.077E-01 | -7.7714E-02 | 3.6052E-01 | -8.0358E-01 |
| 4 | 40.607 | -1.858E-01 | 3.4828E-01 | -3.1403E-01 | 1.054E-01 | 6.1723E-01 | -5.479E-01 |
| 5 | -20.585 | -1.5143E-02 | 3.2803E-01 | -1.1208E-01 | 1.962E-01 | 1.1324E-01 | 5.7873E-02 |
| 6 | -1 | -2.379E-01 | -1.87E-02 | -1.0978E-01 | 4.1248E-02 | 3.4111E-02 | -1.3379E-01 |
| 7 | -50 | -2.8124E-02 | -2.8135E-01 | 4.7751E-02 | 2.7421E-02 | -1.044E-01 | 6.8073E-02 |
| 8 | -3.0777 | 1.9865E-01 | -4.9785E-01 | 4.2663E-01 | -3.1365E-01 | 2.4799E-01 | -8.2421E-02 |
| 9 | -3.0984 | 1.3513E-01 | -2.0956E-01 | 1.8194E-01 | -4.9021E-02 | -1.1928E-02 | 1.3784E-02 |
| 10 | 1.8411 | -4.4433E-01 | 2.1178E-01 | -7.8289E-02 | -3.5234E-02 | -4.1747E-02 | 4.2197E-02 |
| 11 | -22.529 | -2.239E-01 | 9.3984E-02 | -1.1078E-02 | -2.709E-02 | 1.544E-02 | -2.3749E-03 |
| 12 | -5.7341 | 8.6937E-03 | 1.6553E-02 | -1.4806E-02 | 1.4966E-03 | 1.1518E-03 | -2.2148E-04 |
| 13 | -90 | 3.5074E-02 | -7.759E-03 | -2.6024E-03 | 3.9171E-04 | -1.8004E-04 | 4.0802E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.05 | mm | 0.0404 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.98 | mm | 0.24 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.36 | mm | 0.0429 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 25.71 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
