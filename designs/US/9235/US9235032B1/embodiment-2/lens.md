# Miniature camera lens, 6 elements, 3.94 mm, f/2.4

- lens: US9235032B1/embodiment-2
- source: US9235032B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.4
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.94 mm at f/2.4, with a half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.132 | 0.472 | 1.544 / 55.9 | element 1, asphere |
| 2 | -24.565 | -0.009 | air | asphere |
| 3 | infinity | 0.119 | air | stop |
| 4 | 6.844 | 0.26 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.335 | 0.407 | air | asphere |
| 6 | 31.938 | 0.721 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.244 | 0.58 | air | asphere |
| 8 | -2.644 | 0.566 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.13 | 0.05 | air | asphere |
| 10 | 6.695 | 0.336 | 1.632 / 23.4 | element 5, asphere |
| 11 | 2.705 | 0.459 | air | asphere |
| 12 | -65.253 | 0.3 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.744 | 0.461 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.142 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.7919 | 7.1999E-02 | -4.6943E-02 | 2.9413E-02 | -2.0448E-02 | 2.9083E-03 | -7.8312E-03 | 0 |
| 2 | -2.9493 | -5.0884E-02 | 1.1352E-01 | -1.479E-01 | 6.4535E-02 | -1.0894E-02 | 0 | 0 |
| 4 | -10 | -1.3094E-01 | 2.8985E-01 | -4.66E-01 | 6.9284E-01 | -8.0817E-01 | 5.2175E-01 | -1.2137E-01 |
| 5 | -15 | 1.8731E-02 | 8.08E-02 | -1.2295E-01 | 9.2764E-02 | 2.0671E-02 | -8.0317E-02 | 3.6305E-02 |
| 6 | 3 | -7.3844E-02 | -2.5794E-02 | 1.708E-02 | -3.9573E-02 | 1.0725E-02 | 5.5914E-03 | 0 |
| 7 | -5.1861 | -7.7863E-02 | -5.9605E-03 | -1.3629E-02 | 3.0641E-03 | -6.014E-04 | 0 | 0 |
| 8 | 1.6016 | -2.6916E-02 | -8.9804E-03 | 2.7594E-02 | -6.43E-03 | 3.3487E-04 | 0 | 0 |
| 9 | -0.63362 | 1.5221E-01 | -1.162E-01 | 8.8587E-02 | -2.5969E-02 | 2.8794E-03 | 0 | 0 |
| 10 | -2.5857 | -4.9866E-02 | 6.1994E-03 | -9.1336E-04 | -3.0566E-04 | -4.3447E-05 | 2.0781E-05 | 0 |
| 11 | -27.311 | -8.3552E-03 | -7.7296E-03 | 1.5592E-03 | -8.4475E-06 | -2.4505E-05 | 1.5003E-06 | 0 |
| 12 | 3 | -9.7813E-02 | 6.7667E-02 | -3.7741E-02 | 1.3166E-02 | -2.5631E-03 | 2.5689E-04 | -1.0501E-05 |
| 13 | -6.3738 | -7.6152E-02 | 4.2531E-02 | -1.9309E-02 | 6.0091E-03 | -1.2274E-03 | 1.5479E-04 | -1.0868E-05 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 8.5443E-09 |
| 13 | 3.229E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.93 | mm | 0.0554 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.42 | mm | 0.0594 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.12 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
