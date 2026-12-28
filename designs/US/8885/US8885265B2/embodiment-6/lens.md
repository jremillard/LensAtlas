# Zoom lens, 6 elements, 5.006 to 18.632 mm, f/3.22 to 6.82

- lens: US8885265B2/embodiment-6
- source: US8885265B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.006 to 18.632
- f_number: 3.22 to 6.82
- half_field_deg: 38.44 to 11.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 5.006 to 18.632 mm at f/3.22 to 6.82,
with a half field of 38.44 to 11.66 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.0059 | 3.2231 | 38.4368 | 13.0154 | 3.7214 | 3.1633 | 0.419729 |
| 2 | 9.5987 | 4.41323 | 22.1917 | 4.7237 | 8.0328 | 3.2368 | 0.414204 |
| 3 | 18.6322 | 6.82326 | 11.663 | 0.5 | 16.8399 | 2.9101 | 0.406339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.0569 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 5.5458 | 1.8536 | air |  |
| 3 | 10.2011 | 1.3964 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 23.7092 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.7554 | 1.5108 | 1.72916 / 54.7 | element 3 |
| 7 | -6.9269 | 0.5624 | 1.62004 / 36.3 | element 4 |
| 8 | 28.5181 | 0.3959 | air |  |
| 9 | 7.6455 | 1.1376 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 3.7686 | d10 | air |  |
| 11 | 49.4261 | 1.6331 | 1.5431 / 56 | element 6, asphere |
| 12 | -12.0728 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.03919E-04 | 2.2929E-05 | -2.16799E-06 | 5.29717E-08 | -3.5093E-09 | 4.91636E-10 | -1.40233E-11 |
| 4 | 0 | -6.68826E-04 | 6.09261E-05 | -8.82203E-06 | 4.7835E-07 | -8.92087E-09 | 0 | 0 |
| 9 | 0 | -2.92447E-03 | -2.99795E-05 | -7.63346E-05 | 2.54472E-05 | -3.98085E-06 | 0 | 0 |
| 11 | 0 | 2.86077E-04 | -1.51602E-04 | 2.29024E-05 | -1.37883E-06 | 2.86256E-08 | 0 | 0 |
| 12 | 0 | 1.29488E-03 | -3.16584E-04 | 3.82581E-05 | -2.02056E-06 | 3.82556E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.0059 | mm | 0.02 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4198 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.4368 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 9.5987 | mm | 0.0384 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.41417 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 18.6322 | mm | 0.0745 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4063 | mm | 0.00932 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
