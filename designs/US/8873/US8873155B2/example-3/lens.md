# Zoom lens, 11 elements, 6.2 to 29.86 mm, f/1.85 to 2.88

- lens: US8873155B2/example-3
- source: US8873155B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 29.86
- f_number: 1.85 to 2.88
- half_field_deg: 37.11 to 8.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 5 aspheric surfaces. The focal length is 6.2 to 29.86 mm at f/1.85
to 2.88, with a half field of 37.11 to 8.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.2 | 1.85 | 37.11 | 0.4 | 20.57 | 1.59 | 4 | 5.97 |
| 2 | 13.63 | 2.3 | 19 | 9.23 | 7.08 | 1.74 | 5.36 | 8.76 |
| 3 | 29.86 | 2.88 | 8.76 | 18.87 | 2.85 | 0.6 | 13.69 | 7.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.651 | 0.95 | 1.92286 / 18.9 | element 1 |
| 2 | 21.617 | 4.33 | 1.83481 / 42.7 | element 2 |
| 3 | 121.208 | d3 | air |  |
| 4 | 62.677 | 0.7 | 1.7725 / 49.6 | element 3 |
| 5 | 9.091 | 2.45 | air |  |
| 6 | 17.177 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 11.108 | 3.33 | air |  |
| 8 | -29.145 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 84.91 | 0.2 | air |  |
| 10 | 15.49 | 1.27 | 1.95906 / 17.5 | element 6 |
| 11 | 26.324 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.918 | 2.94 | 1.7725 / 49.5 | element 7, asphere |
| 14 | -33.882 | 0.33 | air | asphere |
| 15 | 12.812 | 2.22 | 1.55332 / 71.7 | element 8, asphere |
| 16 | 83.724 | 0.75 | 1.84666 / 23.8 | element 9 |
| 17 | 7.166 | 1.8 | air |  |
| 18 | -15.794 | 1.6 | 1.497 / 81.5 | element 10 |
| 19 | -9.238 | d19 | air |  |
| 20 | 15.678 | 1.97 | 1.76802 / 49.2 | element 11, asphere |
| 21 | 46.933 | d21 | air | asphere |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.142878 | -1.25915E-04 | -3.49292E-07 | -7.40222E-08 | 0 |
| 14 | 0 | 1.33133E-04 | -3.3408E-06 | -1.70725E-08 | 0 |
| 15 | 0.113028 | 1.1721E-04 | -2.728E-06 | 9.52315E-08 | 0 |
| 20 | 0 | -5.2269E-05 | -4.69782E-07 | 4.14261E-08 | -1.55541E-10 |
| 21 | 0 | -7.74213E-05 | -3.72845E-07 | 4.05018E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.13 | mm | 0.0285 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.11 deg, position 1 | 4.23 | mm | 0.0846 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.63 | mm | 0.0545 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.91 | mm | 0.0396 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 29.86 | mm | 0.119 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.32 | mm | 0.0333 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
