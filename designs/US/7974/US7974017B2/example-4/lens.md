# Zoom lens, 7 elements, 4.53 to 21.74 mm, f/2.88 to 6

- lens: US7974017B2/example-4
- source: US7974017B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 21.74
- f_number: 2.88 to 6
- half_field_deg: 45.7 to 9.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 7 aspheric surfaces. The focal length is 4.53 to 21.74 mm at f/2.88 to 6, with a half
field of 45.7 to 9.53 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 2.88 | 45.7 | 19.52 | 0.43 | 1.6 | 2 |
| 2 | 11.5 | 4.6 | 17.69 | 5.44 | 5.84 | 3 | 1.93 |
| 3 | 21.74 | 6 | 9.53 | 1.5 | 12.53 | 5.5 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.636 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 7.24 | 1.7 | air | asphere |
| 3 | 11.787 | 2.4 | 1.92286 / 20.88 | element 2 |
| 4 | 48.425 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.348 | 2.5 | 1.497 / 81.54 | element 3, asphere |
| 7 | -9.947 | 0.05 | air | asphere |
| 8 | 6.622 | 2.2 | 1.883 / 40.76 | element 4 |
| 9 | -97.64 | 0.5 | 2.0033 / 28.27 | element 5 |
| 10 | 3.863 | 1.65 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | -23.453 | 0.9 | 1.497 / 81.54 | element 6 |
| 13 | -422.356 | d13 | air | asphere |
| 14 | 25.456 | 2 | 1.85135 / 40.1 | element 7, asphere |
| 15 | -14.86 | d15 | air | asphere |
| 16 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.68001E-04 | -1.2003E-05 | 8.15486E-08 | 0 |
| 2 | 0 | 2.82841E-04 | -2.88733E-07 | -5.89488E-07 | 5.87539E-09 |
| 6 | 0 | -8.90873E-04 | -2.94121E-05 | -1.92528E-06 | 0 |
| 7 | 0 | 1.31105E-04 | -3.51792E-05 | -8.90851E-07 | 0 |
| 13 | 0 | 1.98305E-04 | -1.3164E-05 | 0 | 0 |
| 14 | 0 | 5E-04 | 0 | 0 | 0 |
| 15 | 0 | 1.04752E-03 | -1.19212E-05 | 4.55281E-07 | -7.25591E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.51 | mm | 0.014 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.44 | mm | 0.0138 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.71 | mm | 0.0109 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
