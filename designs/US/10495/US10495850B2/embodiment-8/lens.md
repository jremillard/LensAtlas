# Miniature camera lens, 6 elements, 4.73 mm, f/2.23

- lens: US10495850B2/embodiment-8
- source: US10495850B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.73
- f_number: 2.23
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The
focal length is 4.73 mm at f/2.23, with a half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.286 | 0.6 | 1.517 / 64.2 | element 1 |
| 2 | 3.009 | 2.185 | air |  |
| 3 | 4.108 | 2.524 | 1.729 / 54.7 | element 2 |
| 4 | 40.244 | 0.117 | air |  |
| 5 | infinity | 0.174 | air | stop |
| 6 | 5.632 | 0.4 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.594 | 0.15 | air | asphere |
| 8 | 4.264 | 1.612 | 1.544 / 56 | element 4, asphere |
| 9 | -4.773 | 0.298 | air | asphere |
| 10 | 2.059 | 0.512 | 1.544 / 56 | element 5, asphere |
| 11 | 2.273 | 1.28 | air | asphere |
| 12 | 5.748 | 0.46 | 1.566 / 37.4 | element 6, asphere |
| 13 | 2.266 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -4.6044 | -4.8102E-02 | 1.7393E-02 | -5.2919E-03 | 0 | 0 | 0 | 0 |
| 7 | -1.1393 | -5.7643E-02 | 1.5784E-02 | 4.0256E-04 | -1.6141E-03 | 2.337E-04 | 0 | 0 |
| 8 | -27.764 | 2.9891E-02 | -2.6974E-02 | 1.452E-02 | -3.3966E-03 | 3.122E-04 | 0 | 0 |
| 9 | 1.7968 | -4.4452E-02 | 2.203E-02 | -9.5881E-03 | 2.9603E-03 | -5.839E-04 | 6.729E-05 | 0 |
| 10 | -4.9741 | 1.5737E-02 | -1.3574E-02 | 1.369E-03 | 1.1532E-04 | -8.0118E-05 | 9.427E-06 | 0 |
| 11 | -1.2329 | 1.1586E-02 | -1.5585E-02 | 3.4599E-03 | -2.6994E-04 | -1.747E-05 | 4.6989E-06 | -2.5586E-07 |
| 12 | -2.1922 | -1.1505E-01 | 4.2848E-02 | -1.4633E-02 | 3.9492E-03 | -6.3002E-04 | 5.2142E-05 | -1.7454E-06 |
| 13 | -8.9402 | -5.0083E-02 | 1.4411E-02 | -3.7255E-03 | 6.9296E-04 | -7.9528E-05 | 5.0859E-06 | -1.3834E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.73 | mm | 0.0189 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.91 | mm | 0.0953 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.1 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.59 | mm | 0.0607 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.42 | mm | 0.0354 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 21.83 | mm | 0.175 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.94 | mm | 0.0555 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
