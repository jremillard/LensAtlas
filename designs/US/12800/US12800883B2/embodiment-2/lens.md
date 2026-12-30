# Wide-angle lens, 7 elements, 4.469 mm, f/2.04

- lens: US12800883B2/embodiment-2
- source: US12800883B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.469
- f_number: 2.04
- half_field_deg: 68.81
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 4 aspheric surfaces. The focal length is 4.469 mm at f/2.04, with a half field of
68.81 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.235 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -93.673 | 1.785 | 1.5891 / 61.25 | element 1 |
| 2 | 2.74 | 1.753 | air |  |
| 3 | -8.561 | 1.019 | 1.7015 / 41.14 | element 2, asphere |
| 4 | -52.455 | 0.385 | air | asphere |
| 5 | 10.997 | 1.504 | 1.7725 / 49.61 | element 3 |
| 6 | -8.089 | 0.339 | air |  |
| 7 | 26.666 | 1.705 | 1.5891 / 61.25 | element 4 |
| 8 | -8.998 | 0.198 | air |  |
| 9 | 6.725 | 2.834 | 1.5928 / 68.35 | element 5 |
| 10 | -3.602 | 0 | air |  |
| 11 | -3.602 | 0.756 | 1.7847 / 25.72 | element 6 |
| 12 | 38.658 | 1.371 | air |  |
| 13 | -577.442 | 3.632 | 1.5891 / 61.16 | element 7, asphere |
| 14 | -35.721 | 0.05 | air | asphere |
| 15 | infinity | 0.7 | 1.5168 / 64.21 |  |
| 16 | infinity | 1.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.5573 | -6.3405E-03 | -1.4399E-03 | -6.2927E-03 | 1.0956E-02 | -8.2678E-03 | 3.4433E-03 | -8.1542E-04 |
| 4 | 112.34 | 1.5055E-04 | -1.6642E-02 | 2.3673E-02 | -1.9474E-02 | 9.9161E-03 | -3.155E-03 | 6.1053E-04 |
| 13 | -0.007708 | 7.1035E-04 | -4.6963E-04 | 1.2993E-04 | -2.1571E-05 | 1.8278E-06 | -2.2763E-08 | -6.9127E-09 |
| 14 | 11.514 | -4.7822E-03 | -2.3741E-04 | 5.9256E-05 | -5.7466E-06 | -3.3915E-07 | 1.7632E-07 | -2.2004E-08 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 3 | 1.0256E-04 | -5.3078E-06 | 0 |
| 4 | -6.5736E-05 | 3.0198E-06 | 0 |
| 13 | 3.4291E-10 | 0 | 0 |
| 14 | 1.367E-09 | -4.3299E-11 | 5.5824E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.469 | mm | 0.0179 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Image height 4.399 mm (half of the printed image circle).
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
