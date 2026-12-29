# Camera lens, 10 elements, 7.91 mm, f/2.8

- lens: US7068440B1/example-4
- source: US7068440B1
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.91
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Photo Imaging, Inc. from the patent "Variable magnification optical
system". It has 10 elements and 4 aspheric surfaces. The focal length is 7.91 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.577 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 27.047 | 3.731 | air |  |
| 3 | infinity | 16.069 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 74.524 | 2.31 | 1.497 / 81.61 | element 2 |
| 6 | -68.367 | 0.1 | air |  |
| 7 | 28.918 | 2.489 | 1.72916 / 54.67 | element 3 |
| 8 | -228.521 | 1 | air |  |
| 9 | 147.163 | 0.8 | 1.8061 / 40.72 | element 4 |
| 10 | 9.12 | 3.716 | air | asphere |
| 11 | -16.948 | 0.8 | 1.72916 / 54.67 | element 5 |
| 12 | 42.631 | 0.1 | air |  |
| 13 | 21.656 | 2.09 | 1.84666 / 23.78 | element 6 |
| 14 | -43.102 | 14.024 | air |  |
| 15 | infinity | 9.402 | 1.84666 / 23.78 |  |
| 16 | infinity | 0.0001 | air |  |
| 17 | infinity | 20.319 | air | stop |
| 18 | 17.93 | 14.393 | 1.58913 / 61.25 | element 7, asphere |
| 19 | 115.918 | 0.1 | air |  |
| 20 | 18.794 | 4.944 | 1.497 / 81.61 | element 8 |
| 21 | -23.675 | 1.044 | air |  |
| 22 | -32.079 | 0.8 | 1.62017 / 24.01 | element 9 |
| 23 | 24.977 | 1.304 | air | asphere |
| 24 | 34.024 | 12.925 | 1.53048 / 55.72 | element 10, asphere |
| 25 | 2087.16 | 7.52 | air |  |
| 26 | infinity | 2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 1 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.006 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 7.6161613E-06 | 4.7486136E-07 | 6.650166E-10 | 2.5798836E-10 | 3.3913668E-22 |
| 18 | 0 | -1.4332058E-05 | -5.9081345E-08 | 4.5921757E-10 | -2.5118972E-11 | 1.9996924E-13 |
| 23 | 0 | 9.3863801E-05 | 9.1807861E-07 | -7.5793945E-09 | 3.9187865E-11 | 1.877642E-12 |
| 24 | 0 | -1.5625831E-05 | 9.6102058E-07 | -3.9124586E-08 | 9.0973752E-10 | -8.4517278E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.91 | mm | 0.0316 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
