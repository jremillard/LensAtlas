# Zoom lens, 14 elements, 41.2 to 169.748 mm, f/4.12 to 5.77

- lens: US8537249B2/embodiment-14
- source: US8537249B2
- example: Embodiment 14, TABLE-US-00053 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.2 to 169.748
- f_number: 4.12 to 5.77
- half_field_deg: 15.07 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The focal length is 41.2
to 169.748 mm at f/4.12 to 5.77, with a half field of 15.07 to 3.57 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 41.1996 | 4.12035 | 15.0682 | 1.3078 | 28.9446 | 2.6426 | 21.7986 | 1.5374 | 15.049757 |
| 2 | 83.6431 | 4.94449 | 7.2735 | 16.2745 | 13.9779 | 6.7391 | 14.5219 | 4.7177 | 15.049331 |
| 3 | 169.7483 | 5.76811 | 3.569 | 29.1281 | 1.1244 | 2.6 | 15.6274 | 7.7514 | 15.046203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.8768 | 4.1776 | 1.48749 / 70.4 | element 1 |
| 2 | -422.8622 | 0.15 | air |  |
| 3 | 38.0009 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 25.0889 | 5 | 1.497 / 81.6 | element 3 |
| 5 | 126.3278 | d5 | air |  |
| 6 | -2293.6864 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 13.039 | 2.7631 | 1.94595 / 18 | element 5 |
| 8 | 25.8497 | 1.8054 | air |  |
| 9 | -43.0632 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 84.6908 | d10 | air |  |
| 11 | 17.5443 | 4.5241 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -347.1134 | 1.5 | air | asphere |
| 13 | infinity | 1.6298 | air | stop |
| 14 | 46.304 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 11.9886 | 3.3962 | 1.48749 / 70.4 | element 9 |
| 16 | 33.9854 | 1.6 | air |  |
| 17 | 21.1904 | 4.7639 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -20.1188 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -32.3797 | d19 | air |  |
| 20 | 42.118 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 15.5087 | d21 | air |  |
| 22 | -23.9548 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 178.3769 | d23 | air |  |
| 24 | 51.0613 | 3.9075 | 1.84666 / 23.8 | element 14 |
| 25 | -54.6606 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.58387E-05 | -1.27993E-08 | -6.8372E-10 | -1.84605E-11 |
| 12 | 0 | 4.68855E-06 | 1.25389E-07 | -4.23695E-09 | 4.87895E-12 |
| 17 | 0 | -2.55071E-05 | 2.36069E-07 | -8.19717E-09 | 7.67427E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.1996 | mm | 0.165 | printed | TABLE-US-00053 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.05 | mm | 0.0602 | printed | TABLE-US-00053 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.0682 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00053 or the text next to it |
| f_2 | focal length | position 2 | 83.6431 | mm | 0.335 | printed | TABLE-US-00053 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.05 | mm | 0.0602 | printed | TABLE-US-00053 or the text next to it |
| f_3 | focal length | position 3 | 169.7483 | mm | 0.679 | printed | TABLE-US-00053 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.05 | mm | 0.0849 | printed | TABLE-US-00053 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
