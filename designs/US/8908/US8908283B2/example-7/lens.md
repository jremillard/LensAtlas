# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 6.1

- lens: US8908283B2/example-7
- source: US8908283B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.7 to 6.1
- half_field_deg: 39.05 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 12 elements and one aspheric surface. The focal length
is 18.5 to 53.4 mm at f/3.7 to 6.1, with a half field of 39.05 to 14.95 degrees. The table gives 3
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
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.7 | 39.05 | 32.3 | 2.71 | 16.54 | 38.132566 |
| 2 | 35.3 | 5.3 | 22.1 | 9.65 | 8.06 | 11.19 | 55.356981 |
| 3 | 53.4 | 6.1 | 14.95 | 2.18 | 12.3 | 6.96 | 74.172569 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.5513 | 1.9 | 1.5168 / 64.1 | element 1 |
| 2 | 15.6014 | 0.17 | 1.55389 / 38.1 | element 2 |
| 3 | 13.3 | 10 | air | asphere |
| 4 | -248.6179 | 1.5 | 1.62299 / 58.2 | element 3 |
| 5 | 34.6127 | 1.1 | air |  |
| 6 | 29.6569 | 3.1 | 1.78472 / 25.7 | element 4 |
| 7 | 74.7181 | d7 | air |  |
| 8 | 53.9942 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | 22.5667 | 4.3 | 1.51823 / 58.9 | element 6 |
| 10 | -29.594 | 0.1 | air |  |
| 11 | 19.0339 | 1.8 | 1.51823 / 58.9 | element 7 |
| 12 | 47.287 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -43.2107 | 2.75 | 2.14352 / 17.8 | element 8 |
| 15 | -17.4145 | 0.8 | 2.0033 / 28.3 | element 9 |
| 16 | 198.6809 | d16 | air |  |
| 17 | infinity | 3.2 | 1.51742 / 52.3 | element 10 |
| 18 | -24.521 | 0.1 | air |  |
| 19 | 90.7179 | 5.7 | 1.497 / 81.6 | element 11 |
| 20 | -16.63 | 1.3 | 1.85026 / 32.4 | element 12 |
| 21 | -55.9527 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.5968E-05 | 5.3443E-08 | -7.4059E-11 | 7.6103E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.14 | mm | 0.153 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.05 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 35.3 | mm | 0.141 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.35 | mm | 0.221 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.18 | mm | 0.297 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
