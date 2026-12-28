# Miniature camera lens, 6 elements, 4.01 mm, f/2.59

- lens: US10495850B2/embodiment-1
- source: US10495850B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2.59
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The
focal length is 4.01 mm at f/2.59, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.863 | 1.003 | 1.729 / 54.7 | element 1 |
| 2 | 3.2 | 3.004 | air |  |
| 3 | 4.591 | 2.608 | 1.772 / 49.6 | element 2 |
| 4 | -24.626 | 0.136 | air |  |
| 5 | infinity | 0.128 | air | stop |
| 6 | 7.129 | 0.4 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.631 | 0.14 | air | asphere |
| 8 | 4.684 | 1.741 | 1.544 / 56 | element 4, asphere |
| 9 | -2.36 | 0.04 | air | asphere |
| 10 | 2.584 | 0.47 | 1.566 / 37.4 | element 5, asphere |
| 11 | 1.884 | 1.359 | air | asphere |
| 12 | 7.187 | 0.46 | 1.614 / 26 | element 6, asphere |
| 13 | 2.53 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.473 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -56.277 | -5.1924E-02 | 2.8564E-02 | -1.5034E-02 | 0 | 0 | 0 | 0 |
| 7 | -1.4614 | -7.9946E-02 | 3.874E-02 | -7.7979E-03 | -9.6898E-04 | 2.9739E-05 | 0 | 0 |
| 8 | -48.623 | 3.6478E-02 | -4.7279E-02 | 3.9218E-02 | -1.3903E-02 | 1.8766E-03 | 0 | 0 |
| 9 | -0.76724 | -8.068E-03 | 1.8218E-03 | -2.2773E-03 | 1.4758E-03 | -5.868E-04 | 1.2402E-04 | 0 |
| 10 | -8.5255 | 1.3719E-02 | -2.5396E-02 | 1.1408E-02 | -3.7403E-03 | 6.774E-04 | -5.2944E-05 | 0 |
| 11 | -1.7859 | -2.206E-02 | -4.2431E-04 | 1.5135E-03 | -5.8729E-04 | 1.2878E-04 | -1.5004E-05 | 7.0349E-07 |
| 12 | -4.872 | -1.0137E-01 | 3.4897E-02 | -1.0429E-02 | 2.4091E-03 | -3.2791E-04 | 2.3129E-05 | -6.6249E-07 |
| 13 | -9.0108 | -5.4324E-02 | 1.7451E-02 | -4.543E-03 | 8.09E-04 | -8.9832E-05 | 5.6069E-06 | -1.4917E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.29 | mm | 0.0743 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.21 | mm | 0.0417 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.25 | mm | 0.13 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.61 | mm | 0.0529 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
