# Zoom lens, 6 elements, 6.87 to 19.44 mm, f/3.4 to 6.3

- lens: US7830616B2/example-1
- source: US7830616B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.87 to 19.44
- f_number: 3.4 to 6.3
- half_field_deg: 32.2 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method". It has 6 elements and 4 aspheric surfaces. The focal length is 6.87 to 19.44 mm at f/3.4 to
6.3, with a half field of 32.2 to 11.9 degrees. The table gives 3 positions.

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
| 1 | 6.87 | 3.4 | 32.2 | 8.99 | 4.3 |
| 2 | 11.56 | 4.5 | 19.3 | 3.74 | 8.16 |
| 3 | 19.44 | 6.3 | 11.9 | 0.63 | 14.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 318.4573 | 0.8 | 1.816 / 46.6 | element 1 |
| 2 | 6.508 | 1.8 | air |  |
| 3 | 7.6276 | 1.2 | 1.8467 / 23.8 | element 2 |
| 4 | 11.5192 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.9722 | 1.4 | 1.5891 / 61.2 | element 3, asphere |
| 7 | -14.4512 | 0.1 | air | asphere |
| 8 | 5.328 | 1.5 | 1.7292 / 54.7 | element 4 |
| 9 | -9.7893 | 0.6 | 1.801 / 35 | element 5 |
| 10 | 2.8699 | d10 | air |  |
| 11 | 196.1714 | 1.8 | 1.5327 / 56.2 | element 6, asphere |
| 12 | -10.6332 | 2.34 | air | asphere |
| 13 | infinity | 0.3 | 1.5444 / 70.5 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | -1.51 | 4.9469E-04 | -2.3989E-06 |
| 7 | 7.49 | 5.1933E-04 | 1.3172E-05 |
| 11 | 0 | 1.6081E-03 | -2.6354E-05 |
| 12 | 0 | 2.142E-03 | -4.3613E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.87 | mm | 0.0275 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.86 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.2 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.56 | mm | 0.0462 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.86 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.44 | mm | 0.0778 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.86 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
