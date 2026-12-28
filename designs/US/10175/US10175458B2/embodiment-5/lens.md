# Miniature camera lens, 5 elements, 8.81 mm, f/2.82

- lens: US10175458B2/embodiment-5
- source: US10175458B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.81
- f_number: 2.82
- half_field_deg: 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.81 mm at f/2.82, with a half field of 13.9 degrees.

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
- Half field: 13.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.655 | air | stop |
| 2 | 2.114 | 1.384 | 1.545 / 56.1 | element 1, asphere |
| 3 | -49.725 | 0.241 | air | asphere |
| 4 | -2.899 | 0.4 | 1.639 / 23.3 | element 2, asphere |
| 5 | -12.733 | 0.249 | air | asphere |
| 6 | 3.247 | 0.39 | 1.544 / 56 | element 3, asphere |
| 7 | 2.167 | 0.217 | air | asphere |
| 8 | -8.258 | 0.5 | 1.66 / 20.4 | element 4, asphere |
| 9 | -3.78 | 0.486 | air | asphere |
| 10 | -4.626 | 0.4 | 1.639 / 23.3 | element 5, asphere |
| 11 | -13.69 | 0.2 | air | asphere |
| 12 | infinity | 4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.491 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.8238E-03 | 6.9578E-04 | -4.5453E-04 | 2.0618E-05 | -2.0054E-06 | 0 |
| 3 | 0 | 7.5348E-03 | 1.1869E-02 | -3.2647E-02 | 2.0423E-02 | -4.0623E-03 | 0 |
| 4 | 0 | 2.4225E-01 | -2.042E-01 | 8.361E-02 | -8.2469E-03 | -2.1723E-03 | 0 |
| 5 | 0 | 3.3905E-01 | -3.1857E-01 | 1.5638E-01 | -2.964E-02 | 5.2027E-05 | 0 |
| 6 | 0 | 4.4463E-02 | -2.8814E-01 | 2.3687E-01 | -1.4546E-01 | 7.732E-02 | -1.7154E-02 |
| 7 | 0 | -5.351E-02 | -1.0991E-01 | 2.2055E-03 | 9.6551E-02 | -7.3826E-02 | 2.2575E-02 |
| 8 | 0 | 1.1535E-01 | -1.8694E-02 | -6.332E-03 | 9.1838E-03 | -7.7795E-03 | 2.5949E-03 |
| 9 | 0 | 6.2763E-02 | 1.6831E-02 | -2.0014E-03 | 3.4418E-02 | -3.4516E-02 | 8.6862E-03 |
| 10 | 0 | -1.002E-01 | 1.6433E-02 | 1.0384E-02 | -2.0554E-02 | 1.5956E-02 | -3.4514E-03 |
| 11 | 0 | -8.6628E-02 | 3.0927E-02 | -1.6455E-02 | 7.6343E-03 | -2.1476E-03 | 2.8927E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.81 | mm | 0.0352 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.76 | mm | 0.0301 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.73 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.11 | mm | 0.0809 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.13 | mm | 0.089 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
