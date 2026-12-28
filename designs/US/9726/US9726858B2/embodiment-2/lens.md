# Miniature camera lens, 6 elements, 6.08 mm, f/2.84

- lens: US9726858B2/embodiment-2
- source: US9726858B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: 2.84
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.08 mm at f/2.84, with a half field of 20.2 degrees.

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
- Half field: 20.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.536 | air | stop |
| 2 | 1.361 | 0.784 | 1.544 / 55.9 | element 1, asphere |
| 3 | -11.386 | 0.046 | air | asphere |
| 4 | 9.181 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.948 | 0.397 | air | asphere |
| 6 | 102.146 | 0.24 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.228 | 0.287 | air | asphere |
| 8 | 4.458 | 0.23 | 1.639 / 23.5 | element 4, asphere |
| 9 | 3.557 | 0.984 | air | asphere |
| 10 | -7.525 | 0.551 | 1.639 / 23.5 | element 5, asphere |
| 11 | -2.453 | 0.177 | air | asphere |
| 12 | -1.583 | 0.261 | 1.544 / 55.9 | element 6, asphere |
| 13 | -6.198 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.12171 | 1.5322E-02 | -1.0098E-02 | 4.0678E-02 | -4.9307E-02 | 2.6221E-02 | 0 |
| 3 | -18.953 | 8.201E-04 | 1.0959E-01 | -1.758E-01 | 1.95E-01 | -8.9096E-02 | 0 |
| 4 | -41.584 | -1.201E-01 | 3.3875E-01 | -3.3622E-01 | 3.1476E-01 | -1.8498E-01 | 0 |
| 5 | 1.2058 | -1.1796E-01 | 4.7479E-01 | -4.595E-01 | 1.0178E+00 | -6.371E-01 | 0 |
| 6 | 0.00000000000055422 | 9.2303E-02 | 1.5357E-01 | 3.5288E-02 | 2.1752E-02 | -1.206E-01 | 0 |
| 7 | 17.369 | 1.2289E-01 | 1.7618E-01 | -2.9343E-01 | 4.6628E-01 | -3.7229E-01 | 0 |
| 8 | 8.0249 | 7.572E-03 | 3.9418E-03 | -6.6134E-04 | -3.8605E-04 | -4.2392E-04 | 0 |
| 9 | 5.0826 | 4.8864E-03 | 2.2836E-03 | -2.2344E-03 | -4.6105E-03 | 0 | 0 |
| 10 | 22.816 | 5.2455E-02 | -1.2326E-01 | 8.0491E-02 | -2.985E-02 | 5.8933E-03 | -1.0186E-04 |
| 11 | -20.21 | 6.5782E-03 | -1.2744E-01 | 9.4986E-02 | -3.5963E-02 | 5.7529E-03 | 3.9104E-06 |
| 12 | -12.672 | -3.4674E-01 | 3.4643E-01 | -1.6999E-01 | 4.1233E-02 | -3.8048E-03 | 7.3339E-06 |
| 13 | 2.4593 | -2.4388E-01 | 2.5869E-01 | -1.3152E-01 | 3.6169E-02 | -5.3744E-03 | 3.4372E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.0243 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.92 | mm | 0.0314 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.11 | mm | 0.0649 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -30.59 | mm | 0.245 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.46 | mm | 0.0437 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
