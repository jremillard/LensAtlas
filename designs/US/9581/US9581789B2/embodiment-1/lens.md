# Miniature camera lens, 5 elements, 6.07 mm, f/2.95

- lens: US9581789B2/embodiment-1
- source: US9581789B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- f_number: 2.95
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.07 mm at f/2.95, with a half field of 18.5 degrees.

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
- Half field: 18.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.481 | 1.076 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.535 | 0.039 | air | asphere |
| 3 | infinity | 0.076 | air | stop |
| 4 | -3.792 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.77 | 0.257 | air | asphere |
| 6 | -453.707 | 0.508 | 1.639 / 23.5 | element 3, asphere |
| 7 | -4.08 | 0.118 | air | asphere |
| 8 | -3.069 | 0.43 | 1.544 / 55.9 | element 4, asphere |
| 9 | 8.031 | 0.555 | air | asphere |
| 10 | -5.163 | 1.247 | 1.544 / 55.9 | element 5, asphere |
| 11 | -6.97 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.772 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.9873 | 2.5541E-01 | -2.3667E-01 | 2.5275E-01 | -1.9345E-01 | 9.457E-02 | -2.1153E-02 |
| 2 | -80.968 | -7.75E-02 | 1.3874E-01 | -5.4777E-02 | -4.6177E-02 | 2.6235E-02 | 1.9462E-03 |
| 4 | -23.206 | -4.3229E-02 | 1.352E-01 | 6.3171E-01 | -2.4918E+00 | 3.4115E+00 | -1.7338E+00 |
| 5 | -14.045 | 1.0824E-01 | 5.3751E-02 | 1.5343E+00 | -4.9947E+00 | 8.0258E+00 | -5.0329E+00 |
| 6 | -90 | -9.3787E-02 | 3.6266E-01 | -4.0357E-01 | 8.8277E-01 | -6.7334E-01 | 0 |
| 7 | -90 | -3.6485E-01 | 1.5094E+00 | -3.5943E+00 | 4.7787E+00 | -2.4502E+00 | 0 |
| 8 | -35.655 | -1.847E-01 | 1.1481E+00 | -2.7288E+00 | 1.7985E+00 | 1.6724E+00 | -1.9421E+00 |
| 9 | -87.165 | 2.0722E-01 | 1.7686E-01 | -9.4692E-01 | 1.1989E+00 | -6.71E-01 | 1.4261E-01 |
| 10 | -78.356 | -3.0083E-02 | 6.6145E-02 | -5.0095E-02 | 9.6423E-03 | 9.487E-05 | -3.8493E-05 |
| 11 | -46.529 | -2.6346E-02 | -1.5986E-02 | 1.6605E-02 | -8.3533E-03 | 1.9654E-03 | -2.0119E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.07 | mm | 0.0243 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.91 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.44 | mm | 0.0515 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.03 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -48.36 | mm | 0.387 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
