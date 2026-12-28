# Miniature camera lens, 4 elements, 2.94 mm, f/2.6

- lens: US8405919B2/embodiment-5
- source: US8405919B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.6
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.94 mm at f/2.6, with a half field
of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.81488 | 0.374 | 1.514 / 56.8 | element 1, asphere |
| 2 | 9.8226 | 0.054 | air | asphere |
| 3 | infinity | 0.354 | air | stop |
| 4 | 2.30647 | 0.252 | 1.535 / 56.3 | element 2, asphere |
| 5 | 2.11146 | 0.506 | air | asphere |
| 6 | -5.1056 | 0.656 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.64169 | 0.05 | air | asphere |
| 8 | -29.2312 | 0.405 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.69294 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.84691 | -3.0187E-02 | -7.70714E-02 | -1.11744E-02 | -1.11484E-01 | 1.68791E-02 | 0 |
| 2 | -30 | -1.41764E-01 | -4.73188E-02 | -1.27282E-01 | 2.97856E-01 | -2.9832E-01 | 0 |
| 4 | 4.3399 | -2.8467E-01 | -6.98347E-02 | -1.94799E-01 | 2.96525E-01 | 2.1962E-01 | -9.69574E-02 |
| 5 | 3.41989 | -1.9593E-01 | -1.59772E-01 | -5.71142E-03 | 9.26092E-02 | -1.36296E-01 | 1.78981E-01 |
| 6 | 0.343575 | -3.33699E-02 | -2.42609E-02 | 1.62702E-01 | -2.31357E-01 | 5.65353E-02 | -6.27849E-03 |
| 7 | -3.82558 | -2.11042E-01 | 1.12918E-01 | 8.68169E-02 | -6.13312E-02 | 1.73963E-02 | -7.35468E-03 |
| 8 | -30 | -2.13249E-01 | 1.06353E-01 | -7.30569E-03 | -2.99691E-03 | 7.37853E-04 | -4.46646E-04 |
| 9 | -6.5502 | -1.46807E-01 | 7.7289E-02 | -3.20617E-02 | 6.59975E-03 | -3.12992E-04 | -5.44347E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.27 | mm | 0.0342 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -84.96 | mm | 0.68 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.24 | mm | 0.00992 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
