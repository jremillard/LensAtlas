# Miniature camera lens, 6 elements, 7.503 mm, f/1.88

- lens: US9411130B2/embodiment-2
- source: US9411130B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.503
- f_number: 1.88
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 7.503 mm at
f/1.88, with a half field of 33.29 degrees.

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
- Half field: 33.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.241 | 1.33 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -18.951 | 0.1 | air | asphere |
| 3 | infinity | 0.21 | air | stop |
| 4 | 9.379 | 0.58 | 1.65055 / 21.53 | element 2, asphere |
| 5 | 2.893 | 0.673 | air | asphere |
| 6 | 10.288 | 0.7 | 1.53113 / 55.75 | element 3, asphere |
| 7 | 15.119 | 0.15 | air | asphere |
| 8 | 15.722 | 0.66 | 1.65055 / 21.53 | element 4, asphere |
| 9 | 20.888 | 0.549 | air | asphere |
| 10 | 506.532 | 1.34 | 1.53113 / 55.75 | element 5, asphere |
| 11 | -1.876 | 0.358 | air | asphere |
| 12 | -9.261 | 0.58 | 1.53113 / 55.75 | element 6, asphere |
| 13 | 2.018 | 0.595 | air | asphere |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.668E-04 | 1.714E-04 | -9.719E-06 | 7.001E-06 | 0 |
| 2 | 0 | 6.778E-03 | -2.383E-04 | -7.137E-05 | 8.642E-06 | 0 |
| 4 | 0 | -1.208E-02 | 4.538E-03 | -1.214E-03 | 1.098E-04 | 0 |
| 5 | 0 | -2.332E-02 | 7.119E-03 | -1.723E-03 | 1.844E-04 | 0 |
| 6 | 0 | -7.712E-03 | -6.377E-04 | -2.862E-06 | -1.837E-05 | 0 |
| 7 | 0 | -1.4E-02 | 2.229E-04 | -1.142E-04 | 2.947E-05 | 0 |
| 8 | 0 | -2.068E-02 | 1.328E-03 | 5.098E-04 | -5.569E-05 | 0 |
| 9 | 0 | -1.866E-02 | 1.44E-03 | 1.91E-04 | -1.891E-05 | 0 |
| 10 | 0 | -9.428E-03 | 1.214E-03 | -1.186E-04 | 2.205E-06 | 0 |
| 11 | -5.247 | -1.01E-02 | 3.01E-03 | -2.261E-04 | 4.775E-06 | 0 |
| 12 | 2.924 | -1.079E-02 | 1.945E-03 | -1.012E-04 | 1.908E-06 | 0 |
| 13 | -8.894 | -1.157E-02 | 1.149E-03 | -8.502E-05 | 2.982E-06 | -3.833E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.503 | mm | 0.03 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.9 | mm | 0.098 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
