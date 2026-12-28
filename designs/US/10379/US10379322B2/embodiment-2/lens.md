# Camera lens, 5 elements, 10.09 mm, f/2.86

- lens: US10379322B2/embodiment-2
- source: US10379322B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.09
- f_number: 2.86
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
10.09 mm at f/2.86, with a half field of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.134 | 0.901 | 1.545 / 56 | element 1, asphere |
| 2 | 65.005 | 0.028 | air | asphere |
| 3 | infinity | 0.271 | air | stop |
| 4 | -5.029 | 0.35 | 1.639 / 23.3 | element 2, asphere |
| 5 | 3.195 | 0.422 | air | asphere |
| 6 | infinity | 0.202 | air |  |
| 7 | 3.123 | 0.884 | 1.66 / 20.4 | element 3, asphere |
| 8 | -7.388 | 0.04 | air | asphere |
| 9 | -22.929 | 0.771 | 1.544 / 55.9 | element 4, asphere |
| 10 | -2.608 | 0.04 | air | asphere |
| 11 | 26.987 | 0.508 | 1.639 / 23.3 | element 5, asphere |
| 12 | 1.939 | 2 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.667 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.43492 | 2.024E-03 | 3.0745E-03 | -3.4964E-03 | 1.1347E-03 | -1.7939E-04 | 0 | 0 |
| 2 | -17.837 | 1.2371E-02 | -2.5422E-03 | 1.5729E-03 | -1.5422E-03 | 2.3627E-04 | 0 | 0 |
| 4 | -51.345 | -1.1773E-01 | 1.4085E-01 | -8.1908E-02 | 2.6562E-02 | -4.6977E-03 | 3.5545E-04 | 0 |
| 5 | -7.1118 | -1.2316E-01 | 1.2874E-01 | -5.4261E-02 | 5.9801E-03 | 3.0622E-03 | -1.0623E-03 | 9.7213E-05 |
| 7 | -2.101 | -4.7105E-02 | -3.7118E-03 | 2.4719E-02 | -1.5507E-02 | 4.3067E-03 | -5.3081E-04 | 2.2613E-05 |
| 8 | -60.684 | 3.0165E-02 | -1.1746E-01 | 1.258E-01 | -6.8593E-02 | 2.0578E-02 | -3.2866E-03 | 2.2518E-04 |
| 9 | -90 | 7.8571E-02 | -1.5267E-01 | 1.4073E-01 | -6.7318E-02 | 1.726E-02 | -2.3291E-03 | 1.3821E-04 |
| 10 | -25.148 | 5.3336E-03 | -7.5867E-02 | 1.0353E-01 | -6.3085E-02 | 1.9829E-02 | -3.2043E-03 | 2.1591E-04 |
| 11 | 86.815 | 4.6721E-02 | -1.7123E-01 | 2.2469E-01 | -1.5602E-01 | 5.9204E-02 | -1.1661E-02 | 9.3793E-04 |
| 12 | -12.797 | 8.8766E-02 | -1.4228E-01 | 1.5124E-01 | -1.0363E-01 | 4.223E-02 | -9.2343E-03 | 8.3277E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.09 | mm | 0.0404 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.01 | mm | 0.0481 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.01 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
