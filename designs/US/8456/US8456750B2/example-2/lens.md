# Zoom lens, 6 elements, 4.066 to 19.162 mm, f/2.82 to 7.04

- lens: US8456750B2/example-2
- source: US8456750B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.066 to 19.162
- f_number: 2.82 to 7.04
- half_field_deg: 40.02 to 9.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and zoom lens
manufacturing method". It has 6 elements and 4 aspheric surfaces. The focal length is 4.066 to
19.162 mm at f/2.82 to 7.04, with a half field of 40.02 to 9.63 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 4.066 | 2.82 | 40.02 | 11.869 | 4.132 |
| 2 | 8.826 | 4.15 | 20.51 | 4.093 | 9.136 |
| 3 | 19.162 | 7.04 | 9.63 | 0.51 | 20 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -253.035 | 0.7 | 1.741 / 52.7 | element 1 |
| 2 | 4.5615 | 1.15 | air |  |
| 3 | 7.9749 | 1.6 | 1.6328 / 23.4 | element 2, asphere |
| 4 | 23.3034 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 5.2777 | 1.6 | 1.76802 / 49.2 | element 3, asphere |
| 7 | -7.4133 | 0.4 | 1.84666 / 23.8 | element 4 |
| 8 | -23.8156 | 0.1 | air |  |
| 9 | 4.581 | 1 | 1.6328 / 23.4 | element 5 |
| 10 | 2.7041 | d10 | air |  |
| 11 | 173.8613 | 1.55 | 1.5311 / 56 | element 6 |
| 12 | -8.7671 | 1.951 | air | asphere |
| 13 | infinity | 0.71 | 1.5168 / 64.1 |  |
| 14 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.326 | -1.48E-04 | -2.6613E-05 | 4.8951E-06 | -2.1788E-07 |
| 4 | 0 | -1.0459E-03 | -2.3503E-05 | 3.277E-06 | -2.6985E-07 |
| 6 | -0.631 | -3.7263E-04 | 1.5056E-05 | -2.0033E-06 | 0 |
| 12 | 0 | 8.08393E-04 | -4.095E-05 | 1.295E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.066 | mm | 0.0163 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.319 | mm | 0.0133 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.02 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.826 | mm | 0.0353 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.319 | mm | 0.0133 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.51 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.162 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.319 | mm | 0.0133 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.63 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
