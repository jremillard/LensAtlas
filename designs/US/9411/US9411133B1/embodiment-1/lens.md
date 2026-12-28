# Miniature camera lens, 5 elements, 5.27 mm, f/2.4

- lens: US9411133B1/embodiment-1
- source: US9411133B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.27
- f_number: 2.4
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.27 mm at f/2.4, with a half field of 22.7 degrees.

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
- Half field: 22.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.611 | 0.787 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.934 | 0.036 | air | asphere |
| 4 | -11.749 | 0.55 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.978 | 0.45 | air | asphere |
| 6 | 5.63 | 0.27 | 1.544 / 55.9 | element 3, asphere |
| 7 | 9.982 | 0.824 | air | asphere |
| 8 | -2.474 | 0.286 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.266 | 0.108 | air | asphere |
| 10 | 2.061 | 0.41 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.587 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.476 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10636 | -8.2211E-03 | 2.9345E-02 | -4.5207E-02 | -3.5354E-02 | 8.6537E-02 | -4.1233E-02 | 0 |
| 3 | -20.368 | -5.384E-02 | 1.4397E-01 | -8.6767E-02 | -2.1093E-02 | 4.1858E-02 | -1.9393E-02 | 0 |
| 4 | -90 | -1.1365E-01 | 2.0677E-01 | 3.3919E-02 | -2.5367E-01 | 1.9572E-01 | -5.3417E-02 | 0 |
| 5 | -8.7888 | -6.4197E-02 | 2.0498E-01 | -2.5349E-01 | 5.8293E-01 | -6.384E-01 | 2.525E-01 | 0 |
| 6 | -90 | -2.828E-01 | 5.7291E-01 | -1.7844E+00 | 4.8988E+00 | -6.5905E+00 | 4.2515E+00 | -1.0803E+00 |
| 7 | 20 | -1.6857E-01 | 2.1729E-01 | -1.4077E-01 | 6.0583E-01 | -6.2811E-01 | 1.7957E-01 | 0 |
| 8 | -58.523 | -1.1095E-01 | 1.4323E-01 | -7.2109E-02 | 3.5677E-02 | -2.5259E-02 | 1.0199E-02 | -1.4712E-03 |
| 9 | 0.016502 | 3.1501E-02 | -1.5481E-01 | 2.8497E-01 | -2.0155E-01 | 6.9548E-02 | -1.1628E-02 | 7.3542E-04 |
| 10 | -15.701 | -3.3843E-01 | 9.6254E-02 | 4.0344E-02 | -2.4756E-02 | 4.6145E-03 | -3.7203E-04 | 1.1138E-05 |
| 11 | -5.8505 | -2.7939E-01 | 1.5941E-01 | -6.5206E-02 | 1.9056E-02 | -4.4807E-03 | 8.3789E-04 | -7.631E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.27 | mm | 0.0211 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.22 | mm | 0.186 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.61 | mm | 0.149 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.23 | mm | 0.146 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
