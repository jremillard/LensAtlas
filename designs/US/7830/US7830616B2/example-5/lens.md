# Zoom lens, 6 elements, 6.57 to 18.57 mm, f/3.3 to 6.2

- lens: US7830616B2/example-5
- source: US7830616B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.57 to 18.57
- f_number: 3.3 to 6.2
- half_field_deg: 33.4 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method". It has 6 elements and 3 aspheric surfaces. The focal length is 6.57 to 18.57 mm at f/3.3 to
6.2, with a half field of 33.4 to 12.2 degrees. The table gives 3 positions.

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
| 1 | 6.57 | 3.3 | 33.4 | 9.45 | 3.74 | 2.73 |
| 2 | 11.04 | 4.4 | 19.9 | 3.92 | 7.97 | 2.53 |
| 3 | 18.57 | 6.2 | 12.2 | 0.62 | 14.74 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.2275 | 0.8 | 1.755 / 52.3 | element 1 |
| 2 | 6.6364 | 1.6 | air |  |
| 3 | 7.1306 | 1.2 | 1.8467 / 23.8 | element 2 |
| 4 | 9.7228 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.8019 | 1.2 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -32.3534 | 0.1 | air |  |
| 8 | 5.5006 | 1.3 | 1.7292 / 54.7 | element 4 |
| 9 | 37.8261 | 0.7 | 1.7552 / 27.5 | element 5 |
| 10 | 3.0545 | d10 | air |  |
| 11 | 44.5185 | 2.2 | 1.5327 / 56.2 | element 6, asphere |
| 12 | -9.5712 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5444 / 70.5 |  |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 1.41 | -1.5319E-03 | -8.2415E-05 |
| 11 | 0 | 8.4264E-04 | -6.4977E-06 |
| 12 | 0 | 1.5279E-03 | -1.7951E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.57 | mm | 0.0263 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.4 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.04 | mm | 0.0442 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.05 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 18.57 | mm | 0.0743 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.73 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
