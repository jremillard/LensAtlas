# Wide-angle lens, 6 elements, 1.9 mm, f/2.6

- lens: US9176300B2/embodiment-3
- source: US9176300B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 2.6
- half_field_deg: 63.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
device and vehicle photographing device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.9 mm at f/2.6, with a half field of 63.5 degrees.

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
- Half field: 63.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.697 | 0.5 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.494 | 1.951 | air | asphere |
| 3 | -4.914 | 3.158 | 1.583 / 30.2 | element 2, asphere |
| 4 | -4.435 | 0.34 | air | asphere |
| 5 | infinity | -0.24 | air | stop |
| 6 | 2.181 | 1.769 | 1.53 / 55.8 | element 3, asphere |
| 7 | -4.448 | 0.439 | air | asphere |
| 8 | -3.562 | 0.5 | 1.66 / 22 | element 4, asphere |
| 9 | 3.267 | 0.05 | air | asphere |
| 10 | 2.773 | 2.216 | 1.53 / 55.8 | element 5, asphere |
| 11 | -2.328 | 0.1 | air | asphere |
| 12 | -7.243 | 0.4 | 1.66 / 22 | element 6, asphere |
| 13 | 46.413 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.017 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8781 | 6.5268E-04 | -9.5817E-06 | -9.9844E-07 | 2.8652E-07 | 0 | 0 |
| 2 | -0.84204 | 6.8057E-03 | 3.0941E-03 | 1.1138E-04 | -1.3744E-04 | 0 | 0 |
| 3 | 4.7983 | -7.9962E-03 | -2.0039E-04 | 1.8269E-04 | 1.5542E-04 | 0 | 0 |
| 4 | 1.5284 | 5.5925E-03 | 2.7696E-03 | 2.3192E-04 | -1.0052E-04 | 0 | 0 |
| 6 | 0.34265 | -1.555E-04 | 1.8305E-03 | -5.9627E-04 | -1.7261E-03 | 0 | 0 |
| 7 | 9.4372 | -1.9412E-02 | -1.5605E-05 | 2.3953E-04 | -8.1178E-04 | 0 | 0 |
| 8 | 3.8198 | -9.8789E-02 | -2.7735E-02 | 1.2696E-02 | -1.5143E-02 | 0 | 0 |
| 9 | -17.042 | -3.5401E-03 | -8.7511E-03 | 6.4451E-03 | -1.6659E-03 | 0 | 0 |
| 10 | -8.9283 | 2.9223E-02 | -3.0702E-03 | 4.8172E-04 | -2.0118E-05 | 0 | 0 |
| 11 | 0.059418 | 1.5884E-02 | -3.2916E-03 | 1.0311E-03 | 8.4316E-05 | 0 | 0 |
| 12 | 5.7529 | -4.3836E-02 | -4.0971E-03 | 5.2458E-04 | -4.7541E-04 | 2.6745E-04 | -1.7561E-05 |
| 13 | -90 | -4.3496E-02 | 2.2665E-03 | 1.2079E-03 | -3.1196E-04 | 1.1174E-04 | -7.4617E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.76 | mm | 0.182 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.47 | mm | 0.0758 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
