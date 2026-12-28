# Zoom lens, 6 elements, 6.87 to 22.73 mm, f/3.4 to 7

- lens: US7830616B2/example-2
- source: US7830616B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.87 to 22.73
- f_number: 3.4 to 7
- half_field_deg: 32.2 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method". It has 6 elements and 4 aspheric surfaces. The focal length is 6.87 to 22.73 mm at f/3.4 to
7, with a half field of 32.2 to 10.2 degrees. The table gives 3 positions.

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
| 1 | 6.87 | 3.4 | 32.2 | 11.06 | 5.04 |
| 2 | 12.52 | 4.7 | 17.9 | 4.36 | 9.77 |
| 3 | 22.73 | 7 | 10.2 | 0.7 | 18.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.2063 | 0.8 | 1.816 / 46.6 | element 1 |
| 2 | 6.0003 | 1.8 | air |  |
| 3 | 6.7256 | 1.3 | 1.8467 / 23.8 | element 2 |
| 4 | 9.2556 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.0409 | 1.4 | 1.592 / 67.1 | element 3, asphere |
| 7 | -15.4552 | 0.1 | air | asphere |
| 8 | 6.6848 | 1.5 | 1.804 / 46.6 | element 4 |
| 9 | -8.6299 | 0.6 | 1.801 / 35 | element 5 |
| 10 | 3.1049 | d10 | air |  |
| 11 | 138.9665 | 1.9 | 1.5327 / 56.2 | element 6, asphere |
| 12 | -10.8596 | 2.3 | air | asphere |
| 13 | infinity | 0.3 | 1.5444 / 70.5 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | -1.11 | -5.0227E-05 | -7.0139E-05 |
| 7 | -2.27 | 7.1409E-05 | -6.6841E-05 |
| 11 | 0 | 1.2722E-03 | -1.1511E-05 |
| 12 | 0 | 1.8659E-03 | -2.7555E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.87 | mm | 0.0275 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.83 | mm | 0.0153 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.2 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.52 | mm | 0.0501 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.83 | mm | 0.0153 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 22.73 | mm | 0.0909 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.83 | mm | 0.0153 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
