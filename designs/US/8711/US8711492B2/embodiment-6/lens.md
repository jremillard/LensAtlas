# Wide-angle lens, 6 elements, 2.66 mm, f/2.4

- lens: US8711492B2/embodiment-6
- source: US8711492B2
- example: Embodiment 6, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2.4
- half_field_deg: 72.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Monofocal photographing lens
assembly". It has 6 elements and 4 aspheric surfaces. The focal length is 2.66 mm at f/2.4, with a
half field of 72.8 degrees.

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
- Half field: 72.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.053 | 1.346 | 1.713 / 53.9 | element 1, asphere |
| 2 | 2.101 | 1.907 | air | asphere |
| 3 | 10.922 | 3.895 | 1.847 / 23.8 | element 2, asphere |
| 4 | 7.979 | 0.108 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 37.736 | 1.557 | 1.516 / 64.1 | element 3 |
| 7 | -3.932 | 0.1 | air |  |
| 8 | -78.125 | 2.527 | 1.729 / 54.7 | element 4 |
| 9 | -4.94 | 0.762 | air |  |
| 10 | 16.905 | 0.692 | 1.847 / 23.8 | element 5 |
| 11 | 3.947 | 0.01 | air |  |
| 12 | 3.947 | 2.718 | 1.729 / 54.7 | element 6 |
| 13 | -34.505 | 1.2 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.2 |  |
| 17 | infinity | 1.727 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.9878 | 3.4568E-04 | -5.3386E-06 | -1.9124E-07 | 3.6428E-09 |
| 2 | -0.24518 | -1.7519E-03 | 2.953E-04 | 2.009E-06 | -5.0397E-07 |
| 3 | -3.3545 | -3.6517E-04 | 3.5571E-05 | 1.3231E-05 | -2.6401E-06 |
| 4 | 5.4478 | 2.2137E-03 | -4.2844E-04 | -3.0429E-04 | 2.5803E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -88.93 | mm | 0.711 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.98 | mm | 0.0558 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.13 | mm | 0.057 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.01 | mm | 0.0401 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
