# Miniature camera lens, 5 elements, 6.31 mm, f/1.3

- lens: US12306465B2/embodiment-9
- source: US12306465B2
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.31
- f_number: 1.3
- half_field_deg: 26.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
head-mounted device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.31 mm at
f/1.3, with a half field of 26.2 degrees.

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
- Half field: 26.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.673 | air | stop |
| 2 | 9.7756 | 2.3 | 1.544 / 56 | element 1, asphere |
| 3 | -12.4297 | 1.322 | air | asphere |
| 4 | -2.4169 | 1.9 | 1.639 / 23.5 | element 2, asphere |
| 5 | -4.063 | 0.299 | air | asphere |
| 6 | 3.5964 | 2.9 | 1.629 / 58.6 | element 3, asphere |
| 7 | 1.6189 | 0.1 | air | asphere |
| 8 | 1.6662 | 1.146 | 1.66 / 20.4 | element 4, asphere |
| 9 | -4.6657 | 0.15 | air | asphere |
| 10 | -3.9214 | 0.5 | 1.705 / 14 | element 5, asphere |
| 11 | 8.5164 | 1.674 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.81702 | -2.69588E-03 | -2.35701E-04 | 1.65992E-05 | -4.24276E-06 | 0 | 0 |
| 3 | -0.480529 | -3.90377E-03 | -3.14553E-04 | 8.05532E-06 | 6.16111E-08 | 0 | 0 |
| 4 | -0.634779 | 1.55934E-02 | -1.99938E-03 | 1.76792E-04 | -3.62046E-06 | 0 | 0 |
| 5 | -3.45873 | 2.39519E-05 | -3.54361E-04 | 2.70557E-05 | -5.128E-07 | 0 | 0 |
| 6 | -0.566682 | -2.90261E-03 | 9.19099E-05 | -7.58688E-06 | 6.26519E-08 | 0 | 0 |
| 7 | -50 | -2.11821E-03 | 3.92982E-05 | -8.57754E-06 | 3.47402E-07 | 0 | 0 |
| 8 | -50 | -4.36537E-04 | -9.64679E-05 | -7.17943E-06 | 2.38211E-07 | 1.79732E-08 | 0 |
| 9 | -9.51697 | 8.34036E-03 | 1.5526E-04 | -3.87839E-05 | -1.51202E-06 | 1.63219E-07 | 0 |
| 10 | -15.5001 | 8.24501E-03 | 1.18368E-04 | 5.54486E-06 | -1.46952E-06 | -5.54643E-08 | 5.1707E-09 |
| 11 | 2.82434 | 7.85415E-03 | -8.02542E-04 | 7.79316E-05 | 9.65606E-06 | -8.26137E-07 | -1.4066E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.31 | mm | 0.0252 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.44 | mm | 0.0835 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.98 | mm | 0.136 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.79 | mm | 0.0863 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00032 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.75 | mm | 0.03 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
