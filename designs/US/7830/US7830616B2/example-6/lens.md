# Zoom lens, 6 elements, 6.52 to 24.57 mm, f/3 to 7

- lens: US7830616B2/example-6
- source: US7830616B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.52 to 24.57
- f_number: 3 to 7
- half_field_deg: 34 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method". It has 6 elements and 3 aspheric surfaces. The focal length is 6.52 to 24.57 mm at f/3 to
7, with a half field of 34 to 9.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 6.52 | 3 | 34 | 11.14 | 3.73 | 2.96 |
| 2 | 12.66 | 4.4 | 17.7 | 4.14 | 9.59 | 2.42 |
| 3 | 24.57 | 7 | 9.5 | 0.51 | 19.82 | 1.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.5947 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 7.3341 | 2 | air |  |
| 3 | 8.1581 | 1.3 | 1.946 / 18 | element 2 |
| 4 | 11.0345 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.3567 | 1.6 | 1.592 / 67.1 | element 3, asphere |
| 7 | -18.0652 | 0.1 | air |  |
| 8 | 5.7006 | 1.5 | 1.883 / 40.8 | element 4 |
| 9 | -10.1432 | 0.6 | 1.9037 / 31.3 | element 5 |
| 10 | 3.1049 | d10 | air |  |
| 11 | -247.6705 | 1.9 | 1.5327 / 56.2 | element 6, asphere |
| 12 | -9.746 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5444 / 70.5 |  |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | -1.08 | -8.3013E-05 | -4.2461E-06 |
| 11 | 0 | 8.8326E-04 | -2.1587E-05 |
| 12 | 0 | 1.3216E-03 | -3.0891E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.52 | mm | 0.0261 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.58 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.0 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 12.66 | mm | 0.0506 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.05 | mm | 0.0162 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 24.57 | mm | 0.0983 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.12 | mm | 0.0125 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
