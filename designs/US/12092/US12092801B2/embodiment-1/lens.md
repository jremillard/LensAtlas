# Telephoto lens, 8 elements, 12.9 mm, f/3.85

- lens: US12092801B2/embodiment-1
- source: US12092801B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.9
- f_number: 3.85
- half_field_deg: 5.84
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, imaging
module and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length is 12.9
mm at f/3.85, with a half field of 5.84 degrees.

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
- Half field: 5.845 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.2905 | 1.2835 | 1.618 / 63.39 | element 1 |
| 2 | -68.5775 | 2.337 | air |  |
| 3 | -27.3535 | 0.354 | 1.755 / 27.58 | element 2 |
| 4 | 13.6942 | 0.2523 | air |  |
| 5 | 8.6676 | 0.9606 | 1.544 / 56.11 | element 3, asphere |
| 6 | 5.1209 | 1.5042 | air | asphere |
| 7 | 12.2059 | 0.8998 | 1.671 / 19.24 | element 4, asphere |
| 8 | 77.404 | 14.7505 | air | asphere |
| 9 | 8.7959 | 1 | 1.618 / 63.39 | element 5 |
| 10 | -32.2079 | 0.03 | air |  |
| 11 | 7.6365 | 1 | 1.658 / 50.88 | element 6 |
| 12 | 30.3382 | 0.3657 | air |  |
| 13 | -61.8517 | 1.9 | 1.717 / 29.62 | element 7 |
| 14 | 4.9794 | 0.3981 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 11.5589 | 0.9633 | 1.544 / 56.11 | element 8, asphere |
| 17 | 123.3922 | 11.5277 | air | asphere |
| 18 | infinity | 0.21 | 1.517 / 64.17 |  |
| 19 | infinity | 0.8634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -2.23E-03 | 2E-05 |
| 6 | 0 | -3.07E-03 | 1E-05 |
| 7 | 0 | -1.1E-04 | 2E-05 |
| 8 | 0 | -2E-04 | 2E-05 |
| 16 | 0 | -2.5E-04 | -1E-05 |
| 17 | 0 | -1.6E-04 | -2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.9 | mm | 0.0516 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 29.968211 | mm | 0.24 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.960652 | mm | 0.0957 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.347396 | mm | 0.203 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.269065 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.252535 | mm | 0.09 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.177776 | mm | 0.121 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.310038 | mm | 0.0505 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 23.29038 | mm | 0.186 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 21.4771): printed element focal length is about 1%
  below what the table's radii and index 1.671 give.
