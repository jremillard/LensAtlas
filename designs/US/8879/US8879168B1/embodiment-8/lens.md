# Miniature camera lens, 4 elements, 1.61 mm, f/2.32

- lens: US8879168B1/embodiment-8
- source: US8879168B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.61
- f_number: 2.32
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.61 mm at f/2.32, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.028 | air | stop |
| 2 | 1.186 | 0.445 | 1.514 / 56.8 | element 1, asphere |
| 3 | -1.1 | 0.05 | air | asphere |
| 4 | -2.126 | 0.18 | 1.583 / 30.2 | element 2, asphere |
| 5 | 1.92 | 0.15 | air | asphere |
| 6 | -0.918 | 0.372 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.767 | 0.052 | air | asphere |
| 8 | 0.652 | 0.391 | 1.583 / 30.2 | element 4, asphere |
| 9 | 0.539 | 0.35 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.152 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.761 | 6.5658E-01 | -7.4461E+00 | 4.9768E+01 | -2.7285E+02 | 0 | 0 | 0 |
| 3 | -22.083 | -4.5729E+00 | 1.9091E+01 | -6.1712E+01 | 3.4943E+01 | 0 | 0 | 0 |
| 4 | -28.416 | -4.6175E+00 | 1.6271E+01 | -6.9946E+01 | 5.1243E+02 | -2.7656E+03 | 5.7177E+03 | 0 |
| 5 | -49.879 | -3.7268E-01 | 3.6376E-01 | -2.2339E+00 | 3.4025E-01 | 0 | 0 | 0 |
| 6 | -2.1111 | 1.4015E+00 | -1.0177E+01 | 5.4947E+01 | -2.2118E+02 | 6.5704E+02 | -1.0523E+03 | 6.0774E+02 |
| 7 | -1.0312 | -3.6295E+00 | 3.0019E+01 | -1.4551E+02 | 3.9987E+02 | -5.04E+02 | 2.2633E+02 | 0 |
| 8 | -11.875 | -8.9434E-01 | 1.1063E+00 | -8.5947E-01 | 1.7394E+00 | -3.3564E+00 | 2.5422E+00 | -6.2829E-01 |
| 9 | -3.1264 | -1.2229E+00 | 2.7311E+00 | -4.4207E+00 | 4.6408E+00 | -2.899E+00 | 9.3393E-01 | -1.1294E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.61 | mm | 0.00644 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.7 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.35 | mm | 0.155 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
