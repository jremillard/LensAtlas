# Miniature camera lens, 6 elements, 6.63 mm, f/2.4

- lens: US11372204B2/embodiment-1
- source: US11372204B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.63
- f_number: 2.4
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.63 mm at f/2.4, with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.707 | air |  |
| 2 | 1.671 | 1.279 | 1.534 / 55.9 | element 1, asphere |
| 3 | -9.604 | 0.049 | air | asphere |
| 4 | -106.021 | 0.22 | 1.669 / 19.4 | element 2, asphere |
| 5 | 5.472 | 0.158 | air | asphere |
| 6 | infinity | 0.193 | air | stop |
| 7 | -79.152 | 0.23 | 1.639 / 23.5 | element 3, asphere |
| 8 | 3.367 | 0.379 | air | asphere |
| 9 | 90.807 | 0.367 | 1.669 / 19.4 | element 4, asphere |
| 10 | -5.475 | 0.04 | air | asphere |
| 11 | -5.35 | 0.24 | 1.544 / 56 | element 5, asphere |
| 12 | 25.958 | 1.201 | air | asphere |
| 13 | -3.702 | 0.759 | 1.534 / 55.9 | element 6, asphere |
| 14 | -11.672 | 0.2 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.095976 | -2.088E-03 | 2.236E-03 | -5.6157E-03 | 3.7027E-03 | -9.2465E-04 | 0 | 0 |
| 3 | 45.723 | 4.8383E-04 | 1.122E-02 | 2.5394E-02 | -2.9837E-02 | 9.3093E-03 | 0 | 0 |
| 4 | 76.911 | 2.3621E-02 | -8.7601E-04 | 3.1804E-02 | -3.2826E-02 | -4.5565E-03 | 8.4482E-03 | 0 |
| 5 | 13.559 | 6.445E-02 | 4.2091E-03 | 7.735E-02 | -1.6094E-01 | 1.168E-01 | -3.6666E-02 | 0 |
| 7 | 90 | -1.5266E-02 | 2.373E-01 | -4.7833E-01 | 1.0421E+00 | -1.6555E+00 | 1.4811E+00 | -5.4326E-01 |
| 8 | -11.225 | -7.8648E-02 | 2.1114E-01 | -2.4837E-01 | 8.2362E-02 | 8.1001E-02 | 0 | 0 |
| 9 | 90 | -1.2158E-01 | -2.7692E-01 | 4.8079E-01 | -1.0176E+00 | 7.514E-01 | 0 | 0 |
| 10 | -73.492 | -2.1685E-01 | -3.6484E-02 | 5.6277E-01 | -2.7062E+00 | 5.2303E+00 | -4.5224E+00 | 1.4848E+00 |
| 11 | 24.205 | -2.9561E-01 | 6.3739E-01 | -5.0677E-01 | -1.5125E+00 | 4.5244E+00 | -4.4195E+00 | 1.4989E+00 |
| 12 | -77.575 | -1.4697E-01 | 4.7999E-01 | -7.0824E-01 | 6.8772E-01 | -4.5195E-01 | 1.7066E-01 | -2.7002E-02 |
| 13 | -19.857 | -1.1008E-01 | 8.2713E-02 | -3.4932E-02 | 1.2468E-02 | -3.2248E-03 | 4.6947E-04 | -2.8044E-05 |
| 14 | -19.568 | -9.7506E-02 | 3.5967E-02 | -4.8333E-03 | -2.2177E-03 | 1.1749E-03 | -2.0384E-04 | 1.2439E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.63 | mm | 0.0265 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.77 | mm | 0.0622 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.05 | mm | 0.0404 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.73 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.13 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.5 | mm | 0.084 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
