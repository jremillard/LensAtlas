# Telephoto lens, 8 elements, 10.6 mm, f/3.61

- lens: US12092801B2/embodiment-2
- source: US12092801B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.6
- f_number: 3.61
- half_field_deg: 7.17
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, imaging
module and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length is 10.6
mm at f/3.61, with a half field of 7.17 degrees.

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
- Half field: 7.175 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.8176 | 1.2181 | 1.618 / 63.39 | element 1 |
| 2 | -67.262 | 0.03 | air |  |
| 3 | -361.9627 | 0.354 | 1.755 / 27.58 | element 2 |
| 4 | 14.0584 | 0.5768 | air |  |
| 5 | 15.0868 | 0.6 | 1.544 / 56.11 | element 3, asphere |
| 6 | 5.7149 | 1.1742 | air | asphere |
| 7 | 8.516 | 0.862 | 1.671 / 19.24 | element 4, asphere |
| 8 | 16.5376 | 19.3615 | air | asphere |
| 9 | 8.6527 | 1 | 1.618 / 63.39 | element 5 |
| 10 | -34.8295 | 0.03 | air |  |
| 11 | 6.6306 | 1 | 1.658 / 50.88 | element 6 |
| 12 | 17.1027 | 0.2353 | air |  |
| 13 | 682.395 | 1.5415 | 1.717 / 29.62 | element 7 |
| 14 | 4.7746 | 0.4621 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 12.2451 | 0.8741 | 1.544 / 56.11 | element 8, asphere |
| 17 | 256.8898 | 11.5277 | air | asphere |
| 18 | infinity | 0.21 | 1.517 / 64.17 |  |
| 19 | infinity | 0.9476 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -2.3E-03 | 9E-05 |
| 6 | 0 | -2.73E-03 | 8E-05 |
| 7 | 0 | -7E-04 | 3E-05 |
| 8 | 0 | -7.7E-04 | 4E-05 |
| 16 | 0 | -2.6E-04 | -1E-05 |
| 17 | 0 | -1.9E-04 | -1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 29.398927 | mm | 0.235 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.79585 | mm | 0.142 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.241401 | mm | 0.138 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.834496 | mm | 0.199 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.282062 | mm | 0.0903 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.787935 | mm | 0.126 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.668472 | mm | 0.0533 | printed | TABLE-US-00004 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 23.522834 | mm | 0.188 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 25.0829): printed element focal length is about 1%
  below what the table's radii and index 1.671 give.
