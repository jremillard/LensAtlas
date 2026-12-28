# Miniature camera lens, 4 elements, 3.88 mm, f/2.57

- lens: US8982483B2/embodiment-5
- source: US8982483B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.57
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.88 mm at f/2.57, with a
half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.65733 | 0.599 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.5599 | 0.321 | air | asphere |
| 4 | -2.07423 | 0.711 | 1.634 / 23.8 | element 2, asphere |
| 5 | -6.9572 | 0.161 | air | asphere |
| 6 | 5.848 | 0.85 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.76979 | 0.942 | air | asphere |
| 8 | -0.57111 | 0.544 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.87551 | 0.4 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.400865 | 2.31089E-02 | -4.24326E-03 | 4.21379E-02 | -7.81835E-02 | 1.59521E-03 |
| 3 | 11.8667 | -2.71596E-02 | -1.14517E-01 | 9.40399E-02 | -2.41208E-01 | -1.41753E-03 |
| 4 | 1.76855 | -9.46983E-02 | 8.37322E-03 | -1.38986E-01 | -3.40376E-03 | -5.19516E-04 |
| 5 | 27.1049 | -1.28146E-01 | 7.35707E-02 | -1.11766E-02 | -1.76765E-02 | 2.66738E-02 |
| 6 | -20 | -1.2752E-01 | 2.84294E-02 | -8.42387E-03 | -1.06406E-02 | 6.21214E-03 |
| 7 | -3.0095 | -3.88382E-02 | -3.05973E-02 | 1.67456E-02 | -6.99149E-03 | 8.38334E-04 |
| 8 | -1.50876 | -6.53471E-04 | -1.71469E-02 | -2.73866E-03 | -1.3105E-03 | 1.75436E-03 |
| 9 | -1.76701 | 5.3622E-02 | -1.9631E-02 | 5.86162E-04 | 4.35792E-04 | -9.5271E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.45 | mm | 0.0676 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
