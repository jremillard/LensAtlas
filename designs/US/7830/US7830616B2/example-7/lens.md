# Zoom lens, 6 elements, 7.01 to 19.76 mm, f/3.2 to 6.1

- lens: US7830616B2/example-7
- source: US7830616B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.01 to 19.76
- f_number: 3.2 to 6.1
- half_field_deg: 31.5 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method". It has 6 elements and 4 aspheric surfaces. The focal length is 7.01 to 19.76 mm at f/3.2 to
6.1, with a half field of 31.5 to 11.7 degrees. The table gives 3 positions.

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
| 1 | 7.01 | 3.2 | 31.5 | 8.29 | 4.6 | 2.17 |
| 2 | 11.81 | 4.3 | 18.9 | 3.68 | 9.03 | 1.69 |
| 3 | 19.76 | 6.1 | 11.7 | 0.87 | 15.61 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.4526 | 0.8 | 1.8348 / 42.7 | element 1 |
| 2 | 8.8195 | 1.6 | air |  |
| 3 | 8.6331 | 1.1 | 1.946 / 18 | element 2 |
| 4 | 11.5035 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.3365 | 1.3 | 1.592 / 67.1 | element 3, asphere |
| 7 | -15.2704 | 0.1 | air | asphere |
| 8 | 5.9716 | 1.4 | 1.755 / 52.3 | element 4 |
| 9 | -19.3366 | 0.5 | 1.801 / 35 | element 5 |
| 10 | 2.8474 | d10 | air |  |
| 11 | -306.9483 | 1.7 | 1.5327 / 56.2 | element 6, asphere |
| 12 | -8.636 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5444 / 70.5 |  |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1.14 | 3.6165E-04 | -1.3854E-06 | 0 |
| 7 | 3.56 | 6.576E-04 | 1.063E-05 | -2.6831E-06 |
| 11 | 0 | -9.5386E-04 | 1.7544E-04 | -4.6617E-06 |
| 12 | 2.16 | 2.348E-04 | 1.4068E-04 | -2.3633E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.01 | mm | 0.028 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.5 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.81 | mm | 0.0472 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.32 | mm | 0.0133 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 19.76 | mm | 0.079 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
