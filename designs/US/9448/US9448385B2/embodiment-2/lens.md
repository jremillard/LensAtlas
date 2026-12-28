# Miniature camera lens, 6 elements, 4.27 mm, f/2

- lens: US9448385B2/embodiment-2
- source: US9448385B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.27 mm at f/2, with a half field of
38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.354 | air | stop |
| 2 | 1.7 | 0.697 | 1.544 / 55.9 | element 1, asphere |
| 3 | 15.354 | 0.052 | air | asphere |
| 4 | -14.912 | 0.227 | 1.639 / 23.5 | element 2, asphere |
| 5 | 10.42 | 0.45 | air | asphere |
| 6 | -166.234 | 0.397 | 1.639 / 23.5 | element 3, asphere |
| 7 | -95.455 | 0.314 | air | asphere |
| 8 | -2.728 | 0.703 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.413 | 0.05 | air | asphere |
| 10 | 3.066 | 0.387 | 1.607 / 26.6 | element 5, asphere |
| 11 | 1.967 | 0.636 | air | asphere |
| 12 | 10.094 | 0.384 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.047 | 0.45 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18993 | -1.0782E-02 | 4.1184E-02 | -9.9585E-02 | 1.0604E-01 | -5.0413E-02 | 1.853E-03 | 0 |
| 3 | -13.911 | -5.9204E-02 | -6.7595E-02 | 2.7703E-01 | -3.5821E-01 | 2.0114E-01 | -4.3769E-02 | 0 |
| 4 | -19.653 | -5.2722E-02 | -1.1357E-02 | 3.0899E-01 | -4.8586E-01 | 3.2543E-01 | -7.498E-02 | 0 |
| 5 | -12.61 | -3.2798E-03 | 3.7169E-02 | 7.8267E-02 | -1.4778E-01 | 8.011E-02 | 7.495E-03 | 0 |
| 6 | -1 | -1.6197E-01 | 2.374E-01 | -1.0502E+00 | 2.1842E+00 | -2.5973E+00 | 1.6141E+00 | -3.9104E-01 |
| 7 | -1 | -9.5365E-02 | 1.2256E-01 | -3.6621E-01 | 5.3969E-01 | -4.5467E-01 | 2.0586E-01 | -3.6203E-02 |
| 8 | -7.2267 | 3.3756E-03 | 4.9267E-02 | -4.2879E-02 | 1.4871E-02 | -1.8524E-03 | 0 | 0 |
| 9 | -2.0861 | 1.7205E-02 | -1.1024E-02 | 1.0261E-03 | 1.8078E-02 | -1.3555E-02 | 3.6847E-03 | -3.6151E-04 |
| 10 | -3.6875 | -8.4845E-02 | 2.0679E-02 | -1.1316E-02 | 1.9349E-03 | -8.7193E-05 | 0 | 0 |
| 11 | -9.4455 | -4.3336E-02 | -5.0806E-04 | 3.8012E-03 | -3.2342E-03 | 1.1377E-03 | -1.6835E-04 | 8.9079E-06 |
| 12 | -5.9716 | -2.0585E-01 | 8.8619E-02 | -2.381E-02 | 4.8739E-03 | -6.9338E-04 | 5.7589E-05 | -2.0776E-06 |
| 13 | -9.252 | -1.1763E-01 | 5.0509E-02 | -1.6696E-02 | 4.03E-03 | -6.1771E-04 | 5.1441E-05 | -1.7531E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.57 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 350.08 | mm | 2.8 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.53 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.43 | mm | 0.0834 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.88 | mm | 0.039 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
