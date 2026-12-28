# Wide-angle lens, 5 elements, 1.67 mm, f/2.07

- lens: US9417438B2/embodiment-6
- source: US9417438B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.67
- f_number: 2.07
- half_field_deg: 46.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.67 mm at f/2.07, with a half field of 46.6 degrees.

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
- Half field: 46.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.501 | 0.305 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.247 | 0.357 | air | asphere |
| 3 | infinity | 0.049 | air | stop |
| 4 | 12.889 | 0.392 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.334 | 0.03 | air | asphere |
| 6 | 2.544 | 0.23 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.729 | 0.126 | air | asphere |
| 8 | -3.891 | 0.726 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.566 | 0.03 | air | asphere |
| 10 | 0.908 | 0.27 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.445 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.843 | 4.7296E-01 | -4.2834E-01 | 6.7234E-01 | -2.5631E-01 | 1.4683E-02 | 0 | 0 |
| 2 | -2.3059 | 9.6548E-01 | -2.5542E+00 | 9.7255E+00 | -1.4882E+01 | 6.465E+00 | 0 | 0 |
| 4 | -86.96 | -1.1651E-01 | -2.9956E+00 | 3.5143E+01 | -2.372E+02 | 4.4466E+02 | 0 | 0 |
| 5 | 9.2483 | -1.0638E+00 | 1.4648E+00 | 3.4927E+00 | -2.8962E+01 | 2.6452E+01 | 0 | 0 |
| 6 | -0.87827 | -1.0307E+00 | -1.7642E+00 | 2.4839E+01 | -1.0007E+02 | 1.9269E+02 | -1.3945E+02 | 0 |
| 7 | -2.8682 | 2.3533E-01 | -4.4161E+00 | 1.9924E+01 | -4.7259E+01 | 5.7534E+01 | -2.7595E+01 | 0 |
| 8 | -8.497 | 8.5182E-01 | -3.0427E+00 | 7.439E+00 | -5.8261E+00 | -1.1151E+01 | 2.5711E+01 | -1.4731E+01 |
| 9 | -1.7188 | 6.3559E-01 | -4.2743E+00 | 1.5593E+01 | -3.6957E+01 | 5.4413E+01 | -4.142E+01 | 1.2216E+01 |
| 10 | -4.1271 | -7.1649E-01 | 7.6299E-01 | -1.7875E+00 | 3.4315E+00 | -3.637E+00 | 1.9571E+00 | -4.1599E-01 |
| 11 | -3.6422 | -4.6492E-01 | 2.9013E-01 | -3.1367E-02 | -1.3503E-01 | 1.2348E-01 | -4.8558E-02 | 7.4909E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.00668 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.44 | mm | 0.3 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.5 | mm | 0.076 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
