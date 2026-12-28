# Miniature camera lens, 6 elements, 4.13 mm, f/2.1

- lens: US9366841B2/example-2
- source: US9366841B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2.1
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.13 mm at f/2.1, with a half field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.442 | 0.565 | 1.535 / 56.1 | element 1, asphere |
| 2 | -5.109 | -0.025 | air | asphere |
| 3 | infinity | 0.063 | air | stop |
| 4 | 2.787 | 0.339 | 1.6355 / 24 | element 2, asphere |
| 5 | 1.205 | 0.221 | air | asphere |
| 6 | 4.063 | 0.606 | 1.535 / 56.1 | element 3, asphere |
| 7 | -4.223 | 0.493 | air | asphere |
| 8 | -1.252 | 0.347 | 1.6142 / 26 | element 4, asphere |
| 9 | -1.864 | 0.025 | air | asphere |
| 10 | 4.269 | 0.514 | 1.535 / 56.1 | element 5, asphere |
| 11 | -1.899 | 0.124 | air | asphere |
| 12 | -3.182 | 0.415 | 1.535 / 56.1 | element 6, asphere |
| 13 | 1.945 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.815 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5302 | -8.012E-03 | 1.071E-02 | -3E-02 | 2.012E-02 | 2.364E-03 | -6.57E-03 | 0 |
| 2 | -172.1 | 1.874E-02 | -7.611E-03 | 3.263E-02 | -4.966E-02 | 1.001E-02 | 2.58E-03 | 0 |
| 4 | -11.94 | 9.143E-03 | -2.174E-02 | 5.124E-02 | -6.783E-02 | 7.778E-03 | 4.338E-03 | -8.002E-03 |
| 5 | -5.216 | 4.034E-02 | -1.31E-02 | -1.655E-02 | -3.91E-03 | 2.559E-03 | -5.434E-04 | -7.361E-03 |
| 6 | -12.95 | 1.18E-02 | 1.303E-02 | -6.147E-03 | 3.48E-02 | -1.493E-02 | 9.846E-04 | 6.733E-04 |
| 7 | -3.238 | -2.248E-02 | 1.301E-02 | -7.431E-02 | 5.05E-02 | -6.288E-03 | -1.521E-03 | -1.611E-04 |
| 8 | 0.3974 | 2.419E-01 | -1.564E-01 | 1.215E-01 | -3.064E-02 | -7.119E-04 | 4.073E-03 | 0 |
| 9 | -0.4369 | -4.915E-02 | 4.233E-02 | 2.514E-03 | -3.558E-03 | -5.412E-03 | 0 | 0 |
| 10 | -17.42 | -1.407E-01 | 3.999E-02 | -1.075E-02 | -1.509E-03 | -1.967E-03 | 0 | 0 |
| 11 | -20.47 | 3.303E-02 | -1.626E-02 | -2.318E-03 | 4.436E-04 | 1.642E-04 | 0 | 0 |
| 12 | -3.169 | 1.486E-03 | 3.863E-03 | 9.2E-05 | -4.057E-05 | -3.995E-05 | 1.148E-06 | 1.324E-06 |
| 13 | -20.44 | -4.467E-02 | 5.836E-03 | -6.978E-04 | 8.093E-06 | 8.086E-06 | 8.094E-07 | -2.979E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.61 | mm | 0.0289 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.87 | mm | 0.063 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.19 | mm | 0.0175 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -3.64383): printed -3.61, the table's element gives
  -3.644.
