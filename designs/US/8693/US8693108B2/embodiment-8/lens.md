# Miniature camera lens, 5 elements, 3.01 mm, f/2.38

- lens: US8693108B2/embodiment-8
- source: US8693108B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 2.38
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.01 mm at f/2.38, with a half field
of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.073 | air | stop |
| 2 | 1.491 | 0.625 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.607 | 0.22 | air | asphere |
| 4 | -1.474 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.422 | 0.203 | air | asphere |
| 6 | -4.782 | 0.304 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.95 | 0.145 | air | asphere |
| 8 | -1.899 | 0.508 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.645 | 0.119 | air | asphere |
| 10 | 4.746 | 0.348 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.648 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.329 | 1.5649E-02 | 7.8899E-02 | -9.0832E-01 | 2.5494E+00 | -4.0862E+00 | 1.3265E+00 |
| 3 | -1 | -1.8941E-01 | -3.2195E-01 | 2.1071E-01 | -1.3181E+00 | 2.1947E+00 | -1.1181E+00 |
| 4 | -0.53352 | -1.9086E-02 | -9.3214E-02 | -1.0015E+00 | 1.4345E+00 | 7.3087E-01 | -7.7428E-01 |
| 5 | -49.724 | -7.0752E-02 | 4.5719E-01 | -6.7495E-01 | -4.0657E-01 | 1.7531E+00 | -1.2295E+00 |
| 6 | -90 | -1.5343E-01 | 2.4201E-01 | -1.6207E+00 | 4.3013E+00 | -7.1183E+00 | 4.1885E+00 |
| 7 | 19.191 | -2.3866E-01 | -3.8921E-01 | 1.3195E+00 | -1.7734E+00 | 9.1418E-01 | 2.5497E-02 |
| 8 | 0.249 | -1.0182E-01 | -3.7933E-01 | 5.1726E-01 | 9.4882E-01 | -1.4838E+00 | 5.2399E-01 |
| 9 | -3.7665 | -3.3653E-01 | 5.0957E-01 | -9.5316E-01 | 1.407E+00 | -9.0081E-01 | 2.0148E-01 |
| 10 | -51.183 | -2.2899E-01 | 3.2536E-02 | 8.9629E-02 | -8.848E-02 | 3.4609E-02 | -4.7918E-03 |
| 11 | -5.4637 | -2.0789E-01 | 1.524E-01 | -8.8899E-02 | 3.2355E-02 | -6.7533E-03 | 5.974E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.59 | mm | 0.0527 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -49.25 | mm | 0.394 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.57 | mm | 0.0126 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
