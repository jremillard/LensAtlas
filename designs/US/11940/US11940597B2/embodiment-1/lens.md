# Telephoto lens, 4 elements, 12.02 mm, f/3.52

- lens: US11940597B2/embodiment-1
- source: US11940597B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.02
- f_number: 3.52
- half_field_deg: 9.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens system,
imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 12.02 mm at f/3.52, with a half field of 9.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.485 | air |  |
| 2 | 3.152 | 2.237 | 1.534 / 56 | element 1, asphere |
| 3 | -11.608 | 0.03 | air | asphere |
| 4 | -100 | 0.865 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.251 | 0.258 | air | asphere |
| 6 | infinity | 1.321 | air | stop |
| 7 | 9.412 | 0.772 | 1.704 / 14 | element 3, asphere |
| 8 | -100 | 0.103 | air | asphere |
| 9 | infinity | 0.099 | air |  |
| 10 | infinity | 0.65 | 1.66 / 20.4 | element 4, asphere |
| 11 | 7.877 | 4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.12238 | -3.7358E-04 | -5.709E-05 | -9.23E-05 | 2.1168E-05 | -4.4445E-06 | 2.7818E-08 | 0 |
| 3 | 0 | 3.0556E-02 | -5.4082E-02 | 6.3745E-02 | -4.7262E-02 | 2.1955E-02 | -5.8822E-03 | 6.8662E-04 |
| 4 | 0 | 1.9018E-02 | -4.5793E-02 | 5.8774E-02 | -4.4384E-02 | 2.1178E-02 | -5.8941E-03 | 7.1966E-04 |
| 5 | -2.3544 | -9.2731E-04 | 2.3691E-04 | 9.2831E-03 | -1.0666E-02 | 9.6409E-03 | -5.0747E-03 | 1.1335E-03 |
| 7 | 0 | 9.5263E-03 | 4.122E-04 | -6.8598E-03 | 2.0336E-02 | -2.0508E-02 | 1.0941E-02 | -2.3297E-03 |
| 8 | 0 | 1.6495E-02 | -2.4221E-02 | 4.5044E-02 | -6.6503E-02 | 7.8895E-02 | -5.0947E-02 | 1.4855E-02 |
| 10 | 0 | -4.3399E-02 | -2.0658E-02 | 2.978E-02 | -3.6447E-02 | 4.0633E-02 | -2.6742E-02 | 8.475E-03 |
| 11 | 0 | -4.8054E-02 | 3.2871E-03 | 1.8298E-03 | -1.1902E-03 | 1.9531E-04 | 2.3916E-06 | 1.1705E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.02 | mm | 0.0481 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.95 | mm | 0.0396 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.26 | mm | 0.0981 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.94 | mm | 0.0955 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
