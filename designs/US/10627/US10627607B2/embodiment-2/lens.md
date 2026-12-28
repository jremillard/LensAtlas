# Wide-angle lens, 8 elements, 2.19 mm, f/2.9

- lens: US10627607B2/embodiment-2
- source: US10627607B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: 2.9
- half_field_deg: 65.91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus including the same". It has 8 elements and 16 aspheric surfaces. The focal
length is 2.19 mm at f/2.9, with a half field of 65.91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 1.053 | 1.58916 / 60.62 | element 1, asphere |
| 2 | 4.357 | 3.515 | air | asphere |
| 3 | -6.774 | 1.964 | 1.65038 / 21.52 | element 2, asphere |
| 4 | -42.222 | 0.156 | air | asphere |
| 5 | -36.73 | 1.422 | 1.63493 / 23.89 | element 3, asphere |
| 6 | -6.683 | 0.1 | air | asphere |
| 7 | 2.486 | 1.661 | 1.58916 / 60.62 | element 4, asphere |
| 8 | 17.144 | 0.471 | air | asphere |
| 9 | infinity | 0.223 | air | stop in the patent, stop |
| 10 | 23.514 | 0.877 | 1.5441 / 56.09 | element 5, asphere |
| 11 | -1.979 | 0.028 | air | asphere |
| 12 | -1.846 | 0.44 | 1.65038 / 21.52 | element 6, asphere |
| 13 | 375.534 | 0.156 | air | asphere |
| 14 | 5.054 | 1.129 | 1.5348 / 55.71 | element 7, asphere |
| 15 | -3.207 | 0.05 | air | asphere |
| 16 | 3.72 | 0.58 | 1.5348 / 55.71 | element 8, asphere |
| 17 | 1.399 | 0.38 | air | asphere |
| 18 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -30 | 4.8786E-03 | -2.4517E-04 | 5.9E-06 | -7.3405E-08 | 4.1641E-10 |
| 2 | -0.6975 | 6.5766E-03 | 3.6511E-04 | -5.0284E-05 | -7.0584E-07 | 9.7448E-08 |
| 3 | -0.1285 | 2.1624E-04 | 2.2605E-05 | 4.2203E-08 | 0 | 0 |
| 4 | -1.5397 | 1.403E-04 | -5.2969E-06 | 0 | 0 | 0 |
| 5 | 14.8436 | 2.544E-04 | -3.0704E-06 | 0 | 0 | 0 |
| 6 | -5.7206 | 3.2255E-04 | -7.8026E-05 | 6.5493E-06 | 0 | 0 |
| 7 | -0.1194 | 5.4461E-04 | 2.3602E-05 | -9.0081E-05 | -1.7286E-05 | 0 |
| 8 | 12.5582 | 9.0423E-05 | -1.783E-03 | 2.8334E-04 | 0 | 0 |
| 10 | 8.1239 | -1.5054E-02 | -6.3236E-03 | -9.7193E-03 | 1.8799E-02 | 0 |
| 11 | 0.6759 | -3.2989E-02 | -8.4955E-03 | -3.1898E-02 | 2.3033E-02 | 0 |
| 12 | 1.1075 | 8.946E-03 | -5.2304E-03 | -6.6465E-03 | 1.3602E-02 | 0 |
| 13 | 90 | -3.0228E-02 | 1.5624E-02 | -1.4261E-03 | -1.5364E-04 | 0 |
| 14 | 2.743 | -2.817E-02 | -6.3268E-03 | 1.4007E-03 | -4.5446E-05 | 0 |
| 15 | -40.9818 | 1.9091E-02 | -1.4042E-02 | 1.6022E-03 | 1.2142E-05 | 0 |
| 16 | 0.3716 | -8.2607E-02 | 3.3974E-03 | 1.4428E-03 | -1.321E-04 | 0 |
| 17 | -6.9169 | -3.0383E-02 | 2.6738E-03 | -1.1613E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.47 | mm | 0.0598 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.64 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.74 | mm | 0.0379 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.82 | mm | 0.0226 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -4.59 | mm | 0.0367 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
