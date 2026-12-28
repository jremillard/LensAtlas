# Miniature camera lens, 5 elements, 3.17 mm, f/2.05

- lens: US9310587B2/embodiment-2
- source: US9310587B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 2.05
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.17 mm at f/2.05, with a half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.152 | 0.374 | 1.57 / 55.9 | element 1, asphere |
| 2 | -2.407 | -0.02 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 1.588 | 0.251 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.203 | 0.264 | air | asphere |
| 6 | 8.734 | 1.243 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.911 | 0.37 | air | asphere |
| 8 | -0.518 | 0.27 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.844 | 0.05 | air | asphere |
| 10 | 1.173 | 0.92 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.787 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 5.5311E-02 | -7.454E-03 | -3.2582E-01 | 9.9213E-01 | -1.4063E+00 | 9.7107E-01 | -2.6508E-01 |
| 2 | -21.77 | 1.0533E-02 | -4.3353E-02 | -4.5053E-03 | 2.4934E-01 | -6.9089E-01 | 7.5454E-01 | -3.0124E-01 |
| 4 | -15.639 | 2.3955E-01 | -8.1719E-01 | 1.8677E+00 | -3.4158E+00 | 4.0669E+00 | -2.7851E+00 | 7.967E-01 |
| 5 | -7.1229 | 9.5589E-03 | -6.4081E-02 | -9.758E-03 | -1.4231E-01 | 3.6037E-01 | -3.787E-01 | 1.5184E-01 |
| 6 | 3.9595 | -2.4772E-02 | 1.2946E-01 | -5.2592E-01 | 1.1391E+00 | -1.4176E+00 | 9.0502E-01 | -2.218E-01 |
| 7 | -9.4389 | -1.8824E-01 | 1.8978E-01 | -3.0844E-01 | 3.1379E-01 | -1.0391E-01 | -3.8973E-02 | 2.2802E-02 |
| 8 | -2.5583 | 6.3544E-02 | -6.1368E-01 | 1.2527E+00 | -1.2296E+00 | 7.5358E-01 | -2.9637E-01 | 5.4328E-02 |
| 9 | -3.2378 | 2.4227E-03 | -2.1169E-01 | 3.5317E-01 | -2.0685E-01 | 5.715E-02 | -9.1907E-03 | 1.0902E-03 |
| 10 | -6.8842 | -6.6756E-02 | 2.4473E-02 | -3.8449E-02 | 3.3292E-02 | -1.5487E-02 | 3.7564E-03 | -3.8796E-04 |
| 11 | -6.3531 | 4.9858E-03 | -3.2875E-02 | 1.7641E-02 | -5.2888E-03 | 9.1334E-04 | -8.61E-05 | 3.3468E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.29 | mm | 0.0823 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.06 | mm | 0.0245 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
