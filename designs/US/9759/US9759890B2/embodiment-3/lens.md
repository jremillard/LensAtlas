# Miniature camera lens, 5 elements, 3.47 mm, f/2.05

- lens: US9759890B2/embodiment-3
- source: US9759890B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.05
- half_field_deg: 41.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 3.47 mm at f/2.05, with a half field of
41.05 degrees.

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
- Half field: 41.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop in the patent, stop |
| 2 | 1.39812 | 0.553 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 26.84025 | 0.062 | air | 2 in the patent, asphere |
| 4 | -5.70998 | 0.229 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 17.13039 | 0.266 | air | 4 in the patent, asphere |
| 6 | 11.3351 | 0.231 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 11.3963 | 0.434 | air | 6 in the patent, asphere |
| 8 | -4.83846 | 0.651 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | -1.11885 | 0.436 | air | 8 in the patent, asphere |
| 10 | -2.44809 | 0.3 | 1.5441 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 1.94609 | 0.4 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.343 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.050293 | -1.6648E-02 | 2.0914E-02 | -8.3964E-02 | 2.2871E-02 | 3.6796E-02 | 2.4713E-02 | -1.2102E-01 |
| 3 | 0 | -2.3587E-02 | -1.3028E-02 | 8.6541E-02 | -1.3371E-01 | -1.1902E-01 | 7.9135E-03 | 8.3475E-02 |
| 4 | 0 | 6.7753E-02 | 5.6707E-02 | 7.9329E-03 | -4.0681E-02 | -8.4743E-02 | -7.1399E-02 | 1.4226E-01 |
| 5 | -744.81 | 7.4241E-02 | 2.3237E-02 | -3.4108E-02 | 7.7844E-02 | -8.7183E-02 | -4.8408E-02 | 7.1656E-02 |
| 6 | -172.88 | -2.4808E-01 | -3.4336E-02 | -1.0686E-01 | 1.8882E-02 | 2.537E-01 | 2.4159E-01 | -2.6507E-01 |
| 7 | 116.3 | -1.9963E-01 | -4.9787E-02 | 1.4629E-02 | 4.3659E-02 | 3.9021E-02 | 4.1244E-02 | 3.4483E-02 |
| 8 | 8.3073 | -3.6356E-03 | -1.481E-02 | -3.1525E-02 | 6.5819E-03 | 4.2367E-03 | 5.9461E-04 | -1.283E-03 |
| 9 | -3.9564 | -7.6679E-02 | 8.042E-02 | -3.6601E-02 | 7.4974E-03 | -3.5697E-04 | 3.9863E-04 | -2.3187E-04 |
| 10 | -3.0811 | -4.5194E-02 | 1.2486E-02 | 7.3211E-04 | -2.3459E-04 | -8.4529E-06 | -6.1302E-06 | 1.3923E-06 |
| 11 | -18.602 | -5.9358E-02 | 1.6922E-02 | -4.2148E-03 | 5.1034E-04 | -3.2042E-05 | -5.0741E-07 | 2.8955E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.553 | mm | 0.0524 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1303.078 | mm | 10.4 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.519 | mm | 0.0202 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.946 | mm | 0.0156 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.05 deg | 3.088 | mm | 0.0618 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
