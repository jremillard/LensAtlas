# Camera lens, 5 elements, 11.51 mm, f/2.55

- lens: US10288845B2/embodiment-14
- source: US10288845B2
- example: Embodiment 14, TABLE-US-00039 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.51
- f_number: 2.55
- half_field_deg: 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.51 mm at f/2.55, with a half field of 12.8 degrees.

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
- Half field: 12.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.11 | air | stop |
| 2 | 2.804 | 2.246 | 1.545 / 56 | element 1, asphere |
| 3 | 13.497 | 0.052 | air | asphere |
| 4 | 53.703 | 0.325 | 1.671 / 19.3 | element 2, asphere |
| 5 | 4.736 | 1.146 | air | asphere |
| 6 | -7.161 | 0.289 | 1.66 / 20.4 | element 3, asphere |
| 7 | -40.226 | 0.247 | air | asphere |
| 8 | 3.571 | 0.841 | 1.671 / 19.3 | element 4, asphere |
| 9 | 27.845 | 0.648 | air | asphere |
| 10 | -7.064 | 0.419 | 1.65 / 21.5 | element 5, asphere |
| 11 | 59.771 | 0.5 | air | asphere |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 3.373 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10799 | -5.7613E-04 | 5.0481E-04 | -8.8827E-05 | 1.5921E-05 | -1.5293E-06 | 0 | 0 |
| 3 | 20.252 | 1.1991E-04 | 4.7394E-03 | -1.978E-03 | 2.0858E-04 | 3.5783E-06 | 0 | 0 |
| 4 | -80.34 | 4.1935E-02 | -3.4361E-02 | 1.5574E-02 | -3.2841E-03 | 2.7237E-04 | 0 | 0 |
| 5 | -41.945 | 1.1295E-01 | -8.6655E-02 | 4.2502E-02 | -1.0039E-02 | 1.2014E-03 | 0 | 0 |
| 6 | 12.247 | 1.7225E-01 | -2.3059E-01 | 1.5004E-01 | -5.0878E-02 | 8.5971E-03 | -5.7152E-04 | 0 |
| 7 | 99 | 1.9043E-01 | -3.0358E-01 | 2.214E-01 | -8.4951E-02 | 1.6303E-02 | -1.2505E-03 | 0 |
| 8 | 2.1313 | 1.7786E-02 | -7.6797E-02 | 7.1756E-02 | -3.0517E-02 | 6.5808E-03 | -5.9644E-04 | 0 |
| 9 | 99 | -4.4982E-02 | 3.1568E-02 | -1.9789E-02 | 1.5993E-02 | -6.9533E-03 | 1.6955E-03 | -1.7419E-04 |
| 10 | 10.486 | -9.4701E-02 | 4.4275E-02 | -7.2973E-03 | -3.5145E-03 | 3.6712E-03 | -1.3052E-03 | 1.7957E-04 |
| 11 | -99 | -6.8194E-02 | 5.5374E-02 | -3.8734E-02 | 2.1228E-02 | -7.3834E-03 | 1.3909E-03 | -1.0774E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.51 | mm | 0.046 | printed | TABLE-US-00039 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.05 | mm | 0.0484 | printed | TABLE-US-00039 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.76 | mm | 0.0621 | printed | TABLE-US-00039 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.25 | mm | 0.106 | printed | TABLE-US-00039 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00039 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.69 | mm | 0.0775 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
