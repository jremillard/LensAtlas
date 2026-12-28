# Telephoto lens, 6 elements, 14.2 mm, f/3.46

- lens: US11262545B2/embodiment-2
- source: US11262545B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.2
- f_number: 3.46
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 14.2 mm at f/3.46, with a half field of 9.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.463 | 2.1 | 1.55 / 50 | element 1, asphere |
| 2 | -100 | 0.119 | air | asphere |
| 3 | 9.891 | 0.388 | 1.693 / 33.7 | element 2, asphere |
| 4 | 2.507 | 0.053 | air | asphere |
| 5 | 3.272 | 0.776 | 1.544 / 56 | element 3, asphere |
| 6 | -6.397 | -0.071 | air | asphere |
| 7 | infinity | 0.306 | air | stop |
| 8 | -4.863 | 1.166 | 1.583 / 30.2 | element 4, asphere |
| 9 | 5.329 | 0.429 | air | asphere |
| 10 | -5.942 | 0.453 | 1.705 / 14 | element 5, asphere |
| 11 | -3.86 | 0.282 | air | asphere |
| 12 | -7.249 | 0.3 | 1.583 / 30.2 | element 6, asphere |
| 13 | -22.4 | 0.64 | air | asphere |
| 14 | infinity | 5 | 1.517 / 64.2 |  |
| 15 | infinity | 2.355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.6748 | -4.9193E-04 | -2.5449E-04 | 6.3957E-05 | -1.315E-05 | 1.0565E-06 | 0 | 0 |
| 2 | -90 | 1.2521E-02 | -2.8188E-03 | 1.5727E-03 | -5.2985E-04 | 9.1252E-05 | 0 | 0 |
| 3 | 25.378 | -3.9301E-02 | 1.9216E-02 | -7.7735E-03 | 1.7285E-03 | -1.7229E-04 | 0 | 0 |
| 4 | 0.91386 | -6.3279E-02 | 2.8024E-02 | -1.2949E-02 | 3.5668E-03 | -4.9195E-04 | 0 | 0 |
| 5 | 0 | 1.0043E-03 | -3.2206E-05 | 1.0664E-04 | 3.1013E-05 | -2.5287E-05 | 0 | 0 |
| 6 | 0 | -1.3901E-03 | -5.089E-04 | 1.9759E-04 | -9.6803E-05 | -1.8337E-06 | 0 | 0 |
| 8 | -1 | -6.8626E-03 | 9.6165E-03 | -1.151E-03 | -4.9308E-04 | 2.2479E-04 | 0 | 0 |
| 9 | 8.8655 | -4.774E-03 | -4.6067E-03 | 8.0885E-03 | -3.7432E-03 | -3.8217E-05 | 0 | 0 |
| 10 | 12.107 | 3.2953E-02 | -5.4513E-02 | 4.389E-02 | -1.8197E-02 | 2.8682E-03 | -1.6885E-04 | 0 |
| 11 | -1 | 3.9942E-02 | -7.8487E-02 | 6.1384E-02 | -2.5647E-02 | 4.5507E-03 | -1.6745E-04 | 0 |
| 12 | 15.383 | -1.4043E-02 | -7.4269E-02 | 6.9198E-02 | -2.9374E-02 | 5.0408E-03 | -4.1676E-04 | 9.1399E-05 |
| 13 | -90 | -4.0391E-02 | -1.666E-02 | 1.7882E-02 | -4.2647E-03 | -2.0957E-03 | 1.1998E-03 | -1.6244E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.2 | mm | 0.0568 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.13 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.95 | mm | 0.0396 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.19 | mm | 0.0335 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.34 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -18.54 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
