# Miniature camera lens, 5 elements, 4.25 mm, f/2.55

- lens: US8804253B2/embodiment-7
- source: US8804253B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.55
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 4.25 mm at f/2.55, with a half field of 33.3
degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 1.57649 | 0.51 | 1.569 / 71.3 | element 1, asphere |
| 3 | 5.9298 | 0.094 | air | asphere |
| 4 | 29.4118 | 0.275 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.7138 | 0.141 | air | asphere |
| 6 | 1.97146 | 0.275 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.96438 | 0.711 | air | asphere |
| 8 | 18.5156 | 0.535 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.4784 | 0.395 | air | asphere |
| 10 | -30.9182 | 0.678 | 1.535 / 56.3 | element 5, asphere |
| 11 | 2.28011 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.421 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.588792 | -8.7687E-03 | -1.81272E-02 | -4.06312E-02 | 2.52073E-02 | -3.45227E-02 | 0 |
| 3 | -1 | -3.09057E-02 | -1.02633E-01 | -2.85102E-02 | 1.25571E-01 | -8.29946E-02 | 0 |
| 4 | -15 | 1.78065E-01 | -1.911E-01 | 1.91969E-01 | -5.68565E-02 | -3.89833E-03 | 0 |
| 5 | -1 | 1.29906E-01 | 4.34846E-02 | 2.37611E-02 | 2.50184E-02 | -1.46225E-02 | 0 |
| 6 | -1.5022 | -2.55361E-01 | 1.93404E-01 | -1.71055E-01 | 1.92814E-01 | -3.90348E-02 | 0 |
| 7 | -4.9295 | -1.2911E-01 | 3.32451E-02 | 3.93013E-02 | -3.00141E-02 | 3.66262E-02 | 1.37904E-04 |
| 8 | -1 | 3.82694E-03 | 2.12856E-02 | -1.01102E-01 | 1.10067E-01 | -5.83205E-02 | 1.15645E-02 |
| 9 | -4.4184 | 6.14128E-03 | -1.07511E-02 | 4.54042E-03 | 6.27125E-03 | -3.35996E-03 | 3.13978E-04 |
| 10 | -1 | -1.69575E-01 | 1.18945E-02 | 1.99962E-02 | -3.68653E-03 | 6.33162E-04 | -2.47705E-04 |
| 11 | -0.960473 | -1.62918E-01 | 6.09555E-02 | -2.11131E-02 | 4.96811E-03 | -6.84575E-04 | 4.00487E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.89 | mm | 0.0711 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 79.23 | mm | 0.634 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.43 | mm | 0.0434 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
