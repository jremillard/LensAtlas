# Miniature camera lens, 5 elements, 3.06 mm, f/2.27

- lens: US9310587B2/embodiment-3
- source: US9310587B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 2.27
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.06 mm at f/2.27, with a half field of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -101.951 | 0.414 | 1.57 / 55.5 | element 1, asphere |
| 2 | -1.942 | -0.056 | air | asphere |
| 3 | infinity | 0.101 | air | stop |
| 4 | 2.008 | 0.237 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.214 | 0.223 | air | asphere |
| 6 | -74.488 | 0.61 | 1.57 / 55.5 | element 3, asphere |
| 7 | -1.914 | 0.6 | air | asphere |
| 8 | -0.74 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.134 | 0.05 | air | asphere |
| 10 | 1.18 | 0.821 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.234 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -4.1541E-02 | 3.1672E-02 | -3.3042E-01 | 9.6643E-01 | -1.4583E+00 | 1.0069E+00 | -2.5893E-01 |
| 2 | -18.83 | -6.0686E-02 | -4.1341E-02 | 7.086E-02 | 1.0801E-01 | -9.5896E-01 | 1.4624E+00 | -6.911E-01 |
| 4 | -22.228 | 1.8677E-01 | -7.4076E-01 | 1.6938E+00 | -3.6955E+00 | 4.2859E+00 | -1.6215E+00 | -9.4251E-01 |
| 5 | -8.4061 | 5.371E-02 | -1.2595E-01 | -3.5179E-02 | -1.4392E-01 | 3.5854E-01 | -3.8129E-01 | 1.1767E-01 |
| 6 | -1 | 3.8951E-03 | 2.1825E-01 | -5.7086E-01 | 1.1253E+00 | -1.3792E+00 | 9.2401E-01 | -2.4446E-01 |
| 7 | -13.884 | -1.8118E-01 | 2.4388E-01 | -3.4589E-01 | 2.7141E-01 | -1.1446E-01 | -1.1124E-02 | 5.7307E-02 |
| 8 | -4.2391 | 4.1589E-01 | -8.4963E-01 | 1.1671E+00 | -1.2146E+00 | 7.6872E-01 | -2.8109E-01 | 3.8248E-02 |
| 9 | -4.4554 | 2.7463E-01 | -3.5308E-01 | 3.1129E-01 | -1.96E-01 | 6.5842E-02 | -8.5005E-03 | 2.2716E-04 |
| 10 | -6.5154 | -1.0926E-01 | 3.7605E-02 | -4.2205E-02 | 3.3736E-02 | -1.5102E-02 | 3.4661E-03 | -3.0618E-04 |
| 11 | -6.1654 | -2.4362E-02 | -1.7885E-02 | 1.2993E-02 | -4.6987E-03 | 9.2687E-04 | -9.5929E-05 | 4.011E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.01 | mm | 0.0641 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
