# Miniature camera lens, 5 elements, 5.02 mm, f/2.72

- lens: US9880373B2/embodiment-8
- source: US9880373B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.02
- f_number: 2.72
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.02 mm at f/2.72, with a half field of 29.8 degrees.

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
- Half field: 29.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 1.531 | 0.799 | 1.544 / 56 | element 1, asphere |
| 3 | -23.299 | 0.139 | air | asphere |
| 4 | -4.118 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 57.216 | 0.173 | air | asphere |
| 6 | -4.555 | 0.32 | 1.639 / 23.5 | element 3, asphere |
| 7 | -5.05 | 0.648 | air | asphere |
| 8 | -100 | 1.033 | 1.514 / 56.8 | element 4, asphere |
| 9 | 3.478 | 0.206 | air | asphere |
| 10 | 4.742 | 1.034 | 1.583 / 30.2 | element 5, asphere |
| 11 | 4.794 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5922 | 5.0432E-02 | 2.6725E-02 | -5.0624E-02 | 5.996E-02 | -3.0597E-02 | 0 | 0 |
| 3 | 7.9633 | 4.6729E-02 | -4.7605E-02 | -5.0337E-02 | 3.8367E-02 | 1.1333E-02 | 0 | 0 |
| 4 | -39.316 | 7.9589E-02 | -2.8671E-01 | 4.2219E-01 | -6.4266E-01 | 6.7787E-01 | -2.606E-01 | 0 |
| 5 | -77.274 | 4.692E-02 | -3.9498E-01 | 1.1603E-01 | 4.6847E-01 | -5.2927E-01 | 1.6656E-01 | 0 |
| 6 | 0 | -1.1093E-01 | 1.3481E-01 | -1.3013E+00 | 3.5233E+00 | -3.7789E+00 | 1.4062E+00 | 1.4135E-03 |
| 7 | 0 | 1.9534E-02 | 4.4514E-02 | -8.2746E-02 | 6.6141E-01 | -7.94E-01 | 2.89E-01 | -6.5683E-04 |
| 8 | 1 | -3.1196E-02 | -3.2862E-02 | 3.9984E-02 | -2.0078E-02 | 5.312E-03 | -5.8444E-04 | 8.003E-06 |
| 9 | -22.251 | 1.8761E-02 | -4.404E-02 | 2.6969E-02 | -9.3748E-03 | 1.8064E-03 | -1.8625E-04 | 8.2384E-06 |
| 10 | -1.4014 | -4.7342E-02 | -1.2419E-02 | 1.5608E-02 | -5.8447E-03 | 1.0199E-03 | -7.4234E-05 | 1.1288E-06 |
| 11 | 0 | -2.82E-02 | -1.4623E-02 | 9.278E-03 | -2.5139E-03 | 3.6311E-04 | -2.6422E-05 | 7.5482E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.02 | mm | 0.0201 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.01 | mm | 0.0481 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -97.33 | mm | 0.779 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 89.9 | mm | 0.719 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
