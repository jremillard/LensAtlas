# Miniature camera lens, 6 elements, 4.17 mm, f/1.8

- lens: US9435983B2/embodiment-7
- source: US9435983B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 1.8
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.17 mm at f/1.8, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.41 | air | stop |
| 2 | 1.795 | 0.733 | 1.544 / 55.9 | element 1, asphere |
| 3 | 20.11 | 0.087 | air | asphere |
| 4 | 2.956 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.669 | 0.405 | air | asphere |
| 6 | 5.382 | 0.539 | 1.544 / 55.9 | element 3, asphere |
| 7 | -10.859 | 0.182 | air | asphere |
| 8 | -2.094 | 0.504 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.705 | 0.06 | air | asphere |
| 10 | 2.364 | 0.386 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.462 | 0.268 | air | asphere |
| 12 | 2.237 | 0.611 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.47 | -0.25 | air | asphere |
| 14 | infinity | 0.75 | air |  |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.037666 | -2.8381E-03 | 3.6477E-03 | -9.8763E-04 | -1.1899E-02 | 1.4694E-02 | -6.256E-03 | 0 |
| 3 | 76.949 | -1.5721E-01 | 3.9997E-01 | -5.7563E-01 | 4.8679E-01 | -2.2892E-01 | 4.3869E-02 | 0 |
| 4 | -42.606 | -1.6608E-01 | 4.1811E-01 | -5.7767E-01 | 4.9992E-01 | -2.4861E-01 | 5.241E-02 | 0 |
| 5 | -15.588 | 1.149E-01 | -2.0761E-01 | 4.2517E-01 | -4.8247E-01 | 2.9499E-01 | -7.0579E-02 | 0 |
| 6 | -68.478 | -1.6509E-02 | -5.8234E-02 | 6.0377E-02 | -1.0158E-01 | 7.6362E-02 | -1.7124E-02 | 0 |
| 7 | 46.871 | -7.6266E-02 | -4.8222E-03 | 8.8906E-02 | -3.2766E-01 | 4.3738E-01 | -2.5337E-01 | 5.2432E-02 |
| 8 | -0.11789 | -2.6867E-02 | 1.6139E-01 | -2.6916E-01 | 2.6023E-01 | -1.0677E-01 | 9.2343E-03 | 0 |
| 9 | -4.264 | -1.7101E-01 | 2.4727E-01 | -2.5469E-01 | 1.8406E-01 | -6.9722E-02 | 1.0126E-02 | 0 |
| 10 | -9.3413 | -3.5494E-02 | 2.8151E-02 | -7.8851E-02 | 4.8697E-02 | -1.6553E-02 | 2.5015E-03 | 0 |
| 11 | -9.944 | -4.8246E-03 | -6.2018E-03 | -1.8615E-02 | 9.7038E-03 | -1.5638E-03 | 7.2802E-05 | 0 |
| 12 | -1.0562 | -3.6435E-01 | 1.7797E-01 | -5.0294E-02 | 1.0717E-02 | -1.7844E-03 | 1.9184E-04 | -9.1871E-06 |
| 13 | -1.2539 | -2.9239E-01 | 1.6716E-01 | -7.4263E-02 | 2.244E-02 | -4.1697E-03 | 4.2226E-04 | -1.7638E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.57 | mm | 0.0286 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.49 | mm | 0.0519 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.69 | mm | 0.0535 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.59 | mm | 0.0687 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.19 | mm | 0.0975 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.95 | mm | 0.0876 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
