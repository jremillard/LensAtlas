# Miniature camera lens, 6 elements, 5.19 mm, f/1.85

- lens: US10073249B2/embodiment-7
- source: US10073249B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 1.85
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.19 mm at f/1.85, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.251 | 0.302 | 1.66 / 20.4 | element 1, asphere |
| 2 | -5.722 | 0.05 | air | asphere |
| 3 | 2.271 | 1 | 1.535 / 55.8 | element 2, asphere |
| 4 | 5.181 | 0.229 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | 2.1 | 0.353 | 1.639 / 23.3 | element 3, asphere |
| 7 | 2.223 | 0.817 | air | asphere |
| 8 | 94.726 | 1.1 | 1.535 / 55.8 | element 4, asphere |
| 9 | -5.03 | 0.143 | air | asphere |
| 10 | -7.511 | 0.471 | 1.583 / 30.2 | element 5, asphere |
| 11 | -4.098 | 0.942 | air | asphere |
| 12 | -35.494 | 0.287 | 1.535 / 55.8 | element 6, asphere |
| 13 | 2.436 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.513 | 1.2375E-02 | 5.4171E-04 | -1.1858E-04 | 7.866E-06 | 0 | 0 | 0 |
| 2 | -30 | 1.7168E-02 | 8.5033E-04 | -6.257E-05 | 1.7132E-05 | 0 | 0 | 0 |
| 3 | -0.45588 | 1.1552E-03 | 5.0807E-03 | -3.5973E-03 | 2.3909E-03 | -7.5805E-04 | 1.0785E-04 | 0 |
| 4 | 3.1527 | -4.6057E-02 | 1.8612E-02 | -4.3537E-03 | -7.5425E-04 | 8.7378E-04 | -1.6659E-04 | 0 |
| 6 | 0.16729 | -6.0873E-02 | 1.9233E-03 | -6.3814E-03 | 3.0392E-03 | -4.6462E-04 | -1.1058E-04 | 0 |
| 7 | -0.49914 | -1.581E-02 | -1.2193E-02 | 2.6843E-03 | 2.7315E-03 | -1.5332E-03 | 2.9965E-04 | 0 |
| 8 | -30 | -9.2995E-03 | -2.7473E-03 | 3.1623E-03 | -1.6321E-03 | 5.6134E-05 | 1.4394E-04 | -2.2524E-05 |
| 9 | 2.1193 | -6.7503E-02 | 1.2206E-02 | 2.1228E-03 | -1.5878E-03 | 5.8249E-05 | 3.4569E-05 | 0 |
| 10 | 4.0155 | -5.2615E-02 | 1.4582E-03 | 6.6661E-03 | -4.0043E-03 | 9.4726E-04 | -1.4444E-04 | 1.3814E-05 |
| 11 | -30 | -1.7555E-02 | 1.3101E-02 | -6.3514E-03 | 1.7029E-03 | -2.3307E-04 | 1.4636E-05 | -2.9797E-07 |
| 12 | -30 | -8.5975E-02 | 3.4216E-02 | -1.0057E-02 | 2.0552E-03 | -2.485E-04 | 1.5898E-05 | -4.1736E-07 |
| 13 | -10.134 | -4.0992E-02 | 1.1663E-02 | -2.6628E-03 | 3.8479E-04 | -3.5795E-05 | 2.0214E-06 | -5.1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.0208 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.29 | mm | 0.218 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.75 | mm | 0.054 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 28.07 | mm | 0.225 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.96 | mm | 0.0717 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.71 | mm | 0.118 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.25 | mm | 0.034 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
