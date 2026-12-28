# Miniature camera lens, 4 elements, 3.29 mm, f/2.8

- lens: US9753247B2/embodiment-1
- source: US9753247B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.29 mm at f/2.8, with a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.827 | 0.42 | 1.544 / 55.9 | element 1, asphere |
| 2 | -14.183 | 0.05 | air | asphere |
| 3 | infinity | 0.772 | air | stop |
| 4 | -0.563 | 0.3 | 1.65 / 21.4 | element 2, asphere |
| 5 | -0.978 | 0.05 | air | asphere |
| 6 | 1.341 | 0.665 | 1.544 / 55.9 | element 3, asphere |
| 7 | 18.822 | 0.391 | air | asphere |
| 8 | -26.455 | 0.762 | 1.544 / 55.9 | element 4, asphere |
| 9 | 4.879 | 0.45 | air | asphere |
| 10 | infinity | 0.353 | 1.517 / 64.2 |  |
| 11 | infinity | 0.186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.4349 | -4.8999E-02 | -9.6766E-02 | -1.0013E-01 | -1.8964E-01 | 0 | 0 | 0 |
| 2 | -49.676 | -1.3794E-01 | -1.3321E-01 | -1.3062E-01 | 1.746E-01 | 0 | 0 | 0 |
| 4 | -2.8619 | -4.341E-01 | 4.3635E-01 | 1.9712E+00 | -1.6552E+00 | -5.6713E+00 | 6.8558E+00 | 4.4716E-02 |
| 5 | -1.1841 | 1.2647E-02 | 2.2574E-01 | 2.5592E-01 | 8.5356E-02 | -3.2475E-01 | -3.6369E-01 | 4.0686E-01 |
| 6 | -13.652 | 1.6924E-02 | 4.0959E-03 | -2.6179E-03 | -4.0356E-04 | 2.6901E-04 | 1.1454E-04 | -5.2767E-05 |
| 7 | 0.066366 | -1.139E-03 | 4.1976E-03 | 2.5558E-04 | -5.6569E-05 | -5.7465E-05 | -2.2894E-05 | -2.7941E-06 |
| 8 | 50 | -1.294E-02 | 1.0384E-02 | 1.0794E-03 | -1.5201E-04 | -8.3774E-05 | -1.5488E-05 | 5.0178E-06 |
| 9 | 0.23606 | -5.49E-02 | 1.0027E-02 | -7.9585E-04 | 6.8378E-05 | 6.7903E-05 | 1.2106E-05 | -4.716E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0132 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.51 | mm | 0.0601 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
