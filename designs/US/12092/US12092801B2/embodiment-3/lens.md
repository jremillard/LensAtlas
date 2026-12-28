# Telephoto lens, 8 elements, 20 mm, f/4.17

- lens: US12092801B2/embodiment-3
- source: US12092801B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 4.17
- half_field_deg: 3.74
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, imaging
module and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length is 20 mm
at f/4.17, with a half field of 3.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.9418 | 1.0839 | 1.618 / 63.39 | element 1 |
| 2 | -412.2696 | 0.1537 | air |  |
| 3 | -53.9572 | 0.354 | 1.755 / 27.58 | element 2 |
| 4 | 15.6453 | 0.2535 | air |  |
| 5 | 12.5951 | 0.6 | 1.544 / 56.11 | element 3, asphere |
| 6 | 5.6097 | 0.4644 | air | asphere |
| 7 | 8.6946 | 0.9264 | 1.671 / 19.24 | element 4, asphere |
| 8 | 16.9475 | 6.3794 | air | asphere |
| 9 | 13.6415 | 0.9379 | 1.618 / 63.39 | element 5 |
| 10 | -30.4589 | 0.03 | air |  |
| 11 | 6.188 | 1 | 1.658 / 50.88 | element 6 |
| 12 | 15.9444 | 0.1665 | air |  |
| 13 | 29.2763 | 1.9 | 1.717 / 29.62 | element 7 |
| 14 | 4.8078 | 0.5743 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 11.8479 | 0.6965 | 1.544 / 56.11 | element 8, asphere |
| 17 | 42.1727 | 15.5277 | air | asphere |
| 18 | infinity | 0.21 | 1.517 / 64.17 |  |
| 19 | infinity | 0.7468 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -2.54E-03 | 7E-05 |
| 6 | 0 | -2.71E-03 | 4E-05 |
| 7 | 0 | -1E-05 | 0 |
| 8 | 0 | -3.6E-04 | 3E-05 |
| 16 | 0 | 9E-05 | -2E-05 |
| 17 | 0 | 1.6E-04 | -2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 23.287536 | mm | 0.186 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.920773 | mm | 0.127 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.106705 | mm | 0.153 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.209106 | mm | 0.202 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.326524 | mm | 0.123 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.704114 | mm | 0.118 | printed | TABLE-US-00008 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.238748 | mm | 0.0659 | printed | TABLE-US-00008 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 29.938271 | mm | 0.24 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 25.4612): printed element focal length is about 1%
  below what the table's radii and index 1.671 give.
