# Miniature camera lens, 5 elements, 3.67 mm, f/2.12

- lens: US9482844B2/embodiment-1
- source: US9482844B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.12
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.67 mm at f/2.12, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.286 | air | stop |
| 2 | 1.452 | 0.542 | 1.514 / 56.8 | element 1, asphere |
| 3 | -19.008 | 0.03 | air | asphere |
| 4 | 13.116 | 0.24 | 1.583 / 30.2 | element 2, asphere |
| 5 | 2.372 | 0.338 | air | asphere |
| 6 | -68.382 | 0.418 | 1.65 / 21.4 | element 3, asphere |
| 7 | 7.847 | 0.236 | air | asphere |
| 8 | -10.577 | 0.698 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.246 | 0.706 | air | asphere |
| 10 | -4.059 | 0.3 | 1.514 / 56.8 | element 5, asphere |
| 11 | 1.952 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.8281 | 1.93E-01 | -4.4905E-02 | -3.121E-02 | -1.7873E-02 | 2.7829E-01 | -2.6761E-01 | 0 |
| 3 | -89.844 | -4.5248E-01 | 2.7748E+00 | -8.3131E+00 | 1.4551E+01 | -1.3904E+01 | 5.3885E+00 | 0 |
| 4 | -99 | -6.5654E-01 | 3.4924E+00 | -1.0186E+01 | 1.7924E+01 | -1.7428E+01 | 7.0073E+00 | 0 |
| 5 | -18.029 | -2.0534E-01 | 1.0927E+00 | -3.3284E+00 | 6.489E+00 | -7.0534E+00 | 3.2678E+00 | 0 |
| 6 | -99 | -3.6157E-01 | 2.5535E-01 | -5.8837E-01 | 9.8206E-01 | -8.9396E-01 | 4.2355E-01 | 0 |
| 7 | -36.174 | -2.1912E-01 | 1.1225E-01 | 1.693E-02 | -7.9707E-02 | 7.5468E-02 | -1.5363E-02 | 0 |
| 8 | 6.4077 | -2.124E-02 | -1.6442E-02 | 1.3627E-01 | -1.2489E-01 | 4.8255E-02 | -7.5266E-03 | 0 |
| 9 | -6.1407 | -2.5466E-01 | 3.9598E-01 | -4.6022E-01 | 4.0948E-01 | -2.048E-01 | 5.0981E-02 | -5.0095E-03 |
| 10 | -15.001 | -1.6887E-01 | 1.5074E-01 | -1.2447E-01 | 6.5017E-02 | -1.8076E-02 | 2.5185E-03 | -1.399E-04 |
| 11 | -13.201 | -7.2986E-02 | 3.4946E-02 | -1.8224E-02 | 5.7535E-03 | -1.0409E-03 | 1.0492E-04 | -4.6128E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.81 | mm | 0.0865 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
