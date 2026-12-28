# Miniature camera lens, 6 elements, 2.97 mm, f/2.45

- lens: US8390940B2/embodiment-1
- source: US8390940B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.97
- f_number: 2.45
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.97 mm at f/2.45, with a
half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.37628 | 0.496 | 1.544 / 55.9 | element 1, asphere |
| 3 | 22.9253 | 0.122 | air | asphere |
| 4 | -52.516 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.49492 | 0.107 | air | asphere |
| 6 | 2.69437 | 0.2 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.70601 | 0.078 | air | asphere |
| 8 | 1.9797 | 0.245 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.78838 | 0.265 | air | asphere |
| 10 | -4.5106 | 0.517 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.77524 | 0.046 | air | asphere |
| 12 | 16.7502 | 0.521 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.78052 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.647244 | 1.94523E-02 | -8.79893E-02 | 1.97305E-01 | -5.99721E-01 | 0 | 0 | 0 |
| 3 | -2 | -9.64344E-02 | -3.95194E-01 | 1.29192E-01 | -2.86778E-02 | 0 | 0 | 0 |
| 4 | -20 | -8.56005E-02 | -2.69281E-01 | -4.72189E-01 | 1.71644E+00 | -7.09346E-01 | 0 | 0 |
| 5 | 2 | 1.10816E-02 | -1.6388E-01 | 2.35052E-01 | 6.84528E-02 | -2.26526E-02 | 0 | 0 |
| 6 | 0.480533 | -5.321E-02 | -1.29643E-01 | 2.79626E-02 | 1.76936E-01 | -9.52055E-02 | 0 | 0 |
| 7 | -2.06385 | -1.01733E-01 | -1.94636E-02 | -4.55105E-02 | -9.02067E-03 | 1.52751E-01 | 0 | 0 |
| 8 | -1.4218 | -2.03176E-01 | -1.16115E-02 | 3.46698E-02 | 5.32974E-03 | -1.07578E-02 | 0 | 0 |
| 9 | -1.04593 | -9.96412E-02 | -1.07564E-01 | -1.86919E-02 | 3.13214E-02 | 2.65311E-02 | 0 | 0 |
| 10 | 15.7868 | 9.70017E-02 | -9.903E-02 | 8.27959E-01 | -2.55298E+00 | 3.5861E+00 | -2.59401E+00 | 7.65091E-01 |
| 11 | -3.04631 | -8.33805E-02 | 6.30231E-02 | 3.43915E-01 | -3.03342E-01 | -6.27815E-02 | 1.2434E-01 | -3.08456E-02 |
| 12 | -1 | -4.1001E-01 | 4.75726E-01 | -3.56331E-01 | 1.81138E-01 | -5.80273E-02 | 1.06713E-02 | -8.54395E-04 |
| 13 | -5.4874 | -2.36448E-01 | 2.27698E-01 | -1.69339E-01 | 8.27418E-02 | -2.56154E-02 | 4.43684E-03 | -3.16521E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.97 | mm | 0.0119 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 127.08 | mm | 1.02 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.33 | mm | 0.0906 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.55 | mm | 0.0124 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
