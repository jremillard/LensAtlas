# Miniature camera lens, 5 elements, 2.09 mm, f/2.25

- lens: US9250420B2/embodiment-7
- source: US9250420B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.25
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.09 mm at f/2.25, with a half field of 43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.002 | air | stop |
| 2 | 4.263 | 0.403 | 1.535 / 55.7 | element 1, asphere |
| 3 | -2.443 | 0.09 | air | asphere |
| 4 | -2.905 | 0.33 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.783 | 0.03 | air | asphere |
| 6 | -1.039 | 0.2 | 1.64 / 23.3 | element 3, asphere |
| 7 | 19.399 | 0.184 | air | asphere |
| 8 | -0.989 | 0.598 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.566 | 0.03 | air | asphere |
| 10 | 0.969 | 0.32 | 1.64 / 23.3 | element 5, asphere |
| 11 | 0.556 | 0.6 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.279 | -7.7783E-02 | -1.0279E+00 | 3.3431E+00 | -9.2796E+00 | -5.8941E+00 | 3.3383E-11 | 3.9887E-12 |
| 3 | -1.529 | -4.8219E-01 | -8.2134E-01 | -1.4642E+00 | 2.7774E+00 | -1.6654E+00 | 2.1612E-11 | 3.1665E-12 |
| 4 | 1 | -2.9345E-01 | -8.0467E-01 | -5.945E+00 | 1.0354E+01 | 1.3747E+00 | -3.0894E+00 | -1.7388E-12 |
| 5 | -19.975 | -3.5167E-01 | -3.2704E+00 | 2.6889E+01 | -1.2814E+02 | 3.1989E+02 | -3.8998E+02 | 1.8214E+02 |
| 6 | -53.22 | -7.5073E-01 | -2.676E-01 | 4.7539E-01 | -1.2689E+00 | 5.9837E+00 | -5.1797E+00 | 2.0127E-13 |
| 7 | -90 | -3.5543E-01 | 3.7727E-01 | -1.3865E+00 | 2.6887E+00 | -2.2353E+00 | 6.7481E-01 | -3.1189E-12 |
| 8 | -2.2436 | -5.8688E-01 | 5.0585E+00 | -1.9797E+01 | 4.4535E+01 | -5.4711E+01 | 3.4631E+01 | -8.9304E+00 |
| 9 | -1.358 | 8.2889E-02 | 2.2661E-01 | -9.4389E-01 | -8.4399E-01 | 5.4078E+00 | -5.3097E+00 | 1.5615E+00 |
| 10 | -17.989 | 6.1296E-01 | -1.3601E+00 | 1.4047E+00 | -7.9088E-01 | 2.0313E-01 | 1.6846E-04 | -7.6132E-03 |
| 11 | -5.7414 | 2.8246E-01 | -7.2813E-01 | 8.0828E-01 | -5.2239E-01 | 1.9872E-01 | -4.1246E-02 | 3.5808E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.00836 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.54 | mm | 0.0123 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
