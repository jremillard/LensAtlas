# Miniature camera lens, 6 elements, 6.8 mm, f/2.45

- lens: US11137577B2/embodiment-1
- source: US11137577B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.8
- f_number: 2.45
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.8 mm at f/2.45, with a half field of 23.4 degrees.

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
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7 | air | stop |
| 2 | 1.696 | 1.133 | 1.54 / 58 | element 1, asphere |
| 3 | -130.063 | 0.261 | air | asphere |
| 4 | -332.076 | 0.2 | 1.642 / 22.5 | element 2, asphere |
| 5 | 2.776 | 0.458 | air | asphere |
| 6 | 6.77 | 0.2 | 1.669 / 19.4 | element 3, asphere |
| 7 | 8.717 | 1.58 | air | asphere |
| 8 | -9.368 | 0.25 | 1.544 / 56 | element 4, asphere |
| 9 | 4.189 | 0.108 | air | asphere |
| 10 | 27.676 | 0.829 | 1.66 / 20.4 | element 5, asphere |
| 11 | -79.378 | 0.091 | air | asphere |
| 12 | -4.076 | 0.28 | 1.534 / 55.9 | element 6, asphere |
| 13 | -4.038 | 0.25 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24942 | 2.8035E-03 | 9.835E-03 | -8.5876E-03 | 4.9456E-03 | -6.9802E-04 | 0 | 0 |
| 3 | 83.504 | 2.0019E-02 | 9.8555E-03 | -1.909E-02 | 2.2702E-02 | -1.23E-02 | 1.8813E-03 | 0 |
| 4 | 90 | -6.1286E-02 | 1.536E-01 | -8.8005E-02 | -5.6092E-04 | 1.7272E-02 | -7.7709E-03 | 0 |
| 5 | -8.3643 | -5.0447E-02 | 1.9246E-01 | -4.6118E-02 | -1.3465E-02 | 4.3161E-03 | 0 | 0 |
| 6 | -12.709 | -2.7423E-02 | 2.6515E-02 | 2.7672E-01 | -3.2772E-01 | 1.5836E-01 | -3.6731E-02 | 0 |
| 7 | 45.691 | -9.9328E-03 | 1.5324E-01 | -1.6564E-01 | 3.2547E-01 | -2.8605E-01 | 7.5719E-02 | 0 |
| 8 | 22.511 | -8.2428E-02 | -8.1297E-02 | 1.5482E-01 | -1.1569E-01 | 4.6748E-02 | -9.9014E-03 | 8.6168E-04 |
| 9 | -2.1677 | -1.5163E-01 | 9.271E-02 | -2.622E-02 | -9.572E-03 | 8.2057E-03 | -1.9264E-03 | 1.5306E-04 |
| 10 | 32.822 | -1.6266E-01 | 2.1993E-01 | -1.5979E-01 | 6.2489E-02 | -1.3349E-02 | 1.4692E-03 | -6.5202E-05 |
| 11 | 0.82451 | -1.8722E-01 | 1.5278E-01 | -7.0335E-02 | 1.7268E-02 | -2.1812E-03 | 1.2647E-04 | -2.312E-06 |
| 12 | -0.25647 | -5.4336E-02 | 6.4174E-02 | -3.0595E-02 | 6.5602E-03 | -6.2518E-04 | 2.0811E-05 | 0 |
| 13 | 0.49648 | 1.0431E-02 | -1.7921E-03 | 3.008E-04 | -1.7243E-04 | 3.137E-05 | -1.4818E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.29 | mm | 0.0343 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.52 | mm | 0.348 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.29 | mm | 0.0423 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 31.19 | mm | 0.25 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 227.81 | mm | 1.82 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
