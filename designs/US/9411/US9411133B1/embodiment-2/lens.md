# Miniature camera lens, 5 elements, 5.31 mm, f/2.5

- lens: US9411133B1/embodiment-2
- source: US9411133B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.31
- f_number: 2.5
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.31 mm at f/2.5, with a half field of 22.3 degrees.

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
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.504 | 0.663 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.436 | 0.04 | air | asphere |
| 4 | 4.998 | 0.4 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.794 | 0.325 | air | asphere |
| 6 | 3.982 | 0.285 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.661 | 0.928 | air | asphere |
| 8 | -2.642 | 0.306 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.839 | 0.194 | air | asphere |
| 10 | 2.212 | 0.281 | 1.64 / 23.3 | element 5, asphere |
| 11 | 1.637 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.087952 | -3.5796E-03 | 3.3779E-02 | -4.6115E-02 | -3.6305E-02 | 8.6358E-02 | -4.0893E-02 | 0 |
| 3 | -90 | -5.8184E-02 | 1.4351E-01 | -8.6916E-02 | -2.1469E-02 | 4.1507E-02 | -1.9618E-02 | 0 |
| 4 | -61.786 | -1.1111E-01 | 2.0541E-01 | 3.3553E-02 | -2.5285E-01 | 1.9676E-01 | -5.2619E-02 | 0 |
| 5 | -8.3476 | -7.8177E-02 | 2.1726E-01 | -2.4354E-01 | 5.8371E-01 | -6.4121E-01 | 2.4943E-01 | 0 |
| 6 | -51.785 | -2.8541E-01 | 5.8023E-01 | -1.782E+00 | 4.901E+00 | -6.5897E+00 | 4.2504E+00 | -1.083E+00 |
| 7 | -13.288 | -1.6287E-01 | 2.2402E-01 | -1.2876E-01 | 6.1274E-01 | -6.249E-01 | 1.8064E-01 | -1.6723E-03 |
| 8 | -50.821 | -1.525E-01 | 1.4511E-01 | -6.916E-02 | 3.6751E-02 | -2.5089E-02 | 1.0057E-02 | 0 |
| 9 | 0.45189 | 2.8305E-02 | -1.5401E-01 | 2.8518E-01 | -2.0157E-01 | 6.9513E-02 | -1.1654E-02 | 7.1842E-04 |
| 10 | -46.915 | -3.4961E-01 | 9.6316E-02 | 4.051E-02 | -2.4634E-02 | 4.6643E-03 | -3.505E-04 | 1.1138E-05 |
| 11 | -18.811 | -2.8562E-01 | 1.5556E-01 | -6.4374E-02 | 1.9424E-02 | -4.4068E-03 | 8.4527E-04 | -7.7575E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.31 | mm | 0.0212 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.84 | mm | 0.119 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -151.4 | mm | 1.21 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.17 | mm | 0.0974 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
