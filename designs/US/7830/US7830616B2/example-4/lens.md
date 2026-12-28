# Zoom lens, 6 elements, 6.57 to 18.57 mm, f/3.3 to 6.1

- lens: US7830616B2/example-4
- source: US7830616B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.57 to 18.57
- f_number: 3.3 to 6.1
- half_field_deg: 33.4 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method". It has 6 elements and 4 aspheric surfaces. The focal length is 6.57 to 18.57 mm at f/3.3 to
6.1, with a half field of 33.4 to 12.2 degrees. The table gives 3 positions.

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
| 1 | 6.57 | 3.3 | 33.4 | 10.32 | 4.34 |
| 2 | 11.04 | 4.3 | 20 | 4.89 | 8.55 |
| 3 | 18.57 | 6.1 | 12.2 | 1.66 | 15.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.6197 | 0.8 | 1.755 / 52.3 | element 1 |
| 2 | 5.8208 | 2 | air |  |
| 3 | 6.2898 | 1.2 | 1.8467 / 23.8 | element 2 |
| 4 | 7.7463 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.6351 | 1.4 | 1.5891 / 61.2 | element 3, asphere |
| 7 | -17.3886 | 0.2 | air | asphere |
| 8 | 4.9282 | 1.5 | 1.7292 / 54.7 | element 4 |
| 9 | -11.0829 | 0.5 | 1.801 / 35 | element 5 |
| 10 | 3.0545 | d10 | air |  |
| 11 | 74.3455 | 1.8 | 1.5327 / 56.2 | element 6, asphere |
| 12 | -10.6382 | 2.8 | air | asphere |
| 13 | infinity | 0.3 | 1.5444 / 70.5 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | -1.75 | 6.8403E-04 | -1.3098E-05 |
| 7 | 6.4 | 4.0542E-04 | -5.5291E-06 |
| 11 | 0 | 1.0613E-03 | -5.8857E-07 |
| 12 | 0 | 1.6429E-03 | -1.181E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.57 | mm | 0.0263 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.36 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.4 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.04 | mm | 0.0442 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.36 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.57 | mm | 0.0743 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.36 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
