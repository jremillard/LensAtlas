# Miniature camera lens, 5 elements, 5.46 mm, f/1.6

- lens: US10197772B2/embodiment-4
- source: US10197772B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: 1.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 5.46 mm at f/1.6, with a half field of 31 degrees.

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.118 | 1 | 1.624 / 47.1 | element 1, asphere |
| 2 | 4.036 | 3.165 | air | asphere |
| 3 | -6.463 | 1.308 | 1.639 / 23.5 | element 2, asphere |
| 4 | -7.743 | 0.156 | air | asphere |
| 5 | 34.494 | 5 | 1.658 / 50.9 | element 3, asphere |
| 6 | -5.721 | 0.365 | air | asphere |
| 7 | infinity | 3.169 | air | stop |
| 8 | 16.763 | 1.978 | 1.534 / 55.9 | element 4, asphere |
| 9 | -2.494 | 0.229 | air | asphere |
| 10 | -1.708 | 0.878 | 1.639 / 23.5 | element 5, asphere |
| 11 | -4.091 | 2.011 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 3.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -32.23 | -1.349E-03 | 3.5058E-05 | 0 | 0 |
| 2 | 0.037074 | -2.318E-03 | -9.8229E-05 | 0 | 0 |
| 3 | -0.56011 | 2.0429E-03 | -3.3147E-06 | 0 | 0 |
| 4 | 0.83316 | 4.5016E-03 | 8.3347E-05 | 0 | 0 |
| 5 | 15.854 | 1.3789E-03 | -3.7333E-05 | 0 | 0 |
| 6 | -0.06332 | 4.6908E-04 | -2.5934E-06 | 0 | 0 |
| 8 | 0.54452 | 3.3761E-03 | -1.4E-04 | 9.0097E-07 | 9.2144E-08 |
| 9 | -7.996 | 3.8903E-03 | -2.0975E-03 | 2.7676E-04 | -8.8743E-06 |
| 10 | -5.4337 | 1.5708E-03 | -1.1097E-03 | 1.9045E-04 | -6.5813E-06 |
| 11 | -23.438 | 1.3413E-03 | 4.0165E-04 | -1.4768E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.18 | mm | 0.0654 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -101.74 | mm | 0.814 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.84 | mm | 0.0627 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.22 | mm | 0.0338 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.36 | mm | 0.0429 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
