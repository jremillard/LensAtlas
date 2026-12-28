# Wide-angle lens, 6 elements, 1.86 mm, f/2

- lens: US10670833B2/embodiment-2
- source: US10670833B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.86
- f_number: 2
- half_field_deg: 57.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length is
1.86 mm at f/2, with a half field of 57.3 degrees.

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
- Half field: 57.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.432 | 2.977 | 1.518 / 59 | element 1 |
| 2 | 3.041 | 2.667 | air |  |
| 3 | 36.436 | 4 | 1.614 / 26 | element 2, asphere |
| 4 | -5.224 | 0.129 | air | asphere |
| 5 | infinity | 0.751 | air | stop |
| 6 | -24.39 | 0.47 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.287 | 0.3 | air | asphere |
| 8 | 6.925 | 1.402 | 1.534 / 55.9 | element 4, asphere |
| 9 | 212.185 | 0.14 | air | asphere |
| 10 | 2.033 | 2.7 | 1.534 / 55.9 | element 5, asphere |
| 11 | -2.303 | 0.341 | air | asphere |
| 12 | -1.156 | 1.551 | 1.66 / 20.4 | element 6, asphere |
| 13 | -1.281 | 0.6 | air | asphere |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 1.028 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 65.468 | 3.1956E-03 | -1.2762E-04 | -1.7534E-06 | 0 | 0 |
| 4 | 0.18446 | -1.3293E-04 | 2.6523E-05 | 7.2117E-05 | 0 | 0 |
| 6 | 99 | -2.7229E-02 | -1.6559E-01 | 2.8519E-01 | -2.0923E-01 | 5.5404E-02 |
| 7 | -0.17489 | -7.191E-02 | -6.1994E-03 | 2.6357E-02 | -1.2994E-02 | 1.9257E-03 |
| 8 | -31.045 | 1.9421E-02 | -1.8725E-02 | 8.6501E-03 | -1.7691E-03 | 1.3089E-04 |
| 9 | -99 | -8.3201E-02 | 3.0619E-02 | -9.6767E-03 | 1.7299E-03 | -1.13E-04 |
| 10 | -6.6288 | -2.4662E-02 | 7.9531E-03 | -2.9509E-03 | 4.8228E-04 | -2.5993E-05 |
| 11 | -0.42927 | 2.6186E-02 | -8.2197E-03 | 1.9777E-03 | -2.4709E-04 | 1.3761E-05 |
| 12 | -2.5908 | 2.4051E-02 | -6.4991E-03 | 1.4859E-03 | -2.0889E-04 | 1.1422E-05 |
| 13 | -1.8553 | 3.8883E-02 | -2.7198E-03 | -9.6938E-05 | 5.2329E-06 | 7.9462E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.86 | mm | 0.00744 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.16 | mm | 0.0573 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.73 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.38 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.57 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
