# Zoom lens, 7 elements, 4.53 to 21.74 mm, f/2.88 to 6

- lens: US7974017B2/example-3
- source: US7974017B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 21.74
- f_number: 2.88 to 6
- half_field_deg: 45.85 to 9.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus". It has
7 elements and 7 aspheric surfaces. The focal length is 4.53 to 21.74 mm at f/2.88 to 6, with a half
field of 45.85 to 9.55 degrees. The table gives 3 positions.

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
| 1 | 4.53 | 2.88 | 45.855 | 19.37 | 0.38 | 1.6 | 2.2 |
| 2 | 11.5 | 4.63 | 17.695 | 5.47 | 6.22 | 3 | 1.88 |
| 3 | 21.74 | 6 | 9.555 | 1.5 | 12.06 | 6.6 | 1.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.301 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 7.369 | 1.7 | air | asphere |
| 3 | 12.063 | 2.4 | 1.92286 / 20.88 | element 2 |
| 4 | 52.975 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.148 | 2.5 | 1.497 / 81.54 | element 3, asphere |
| 7 | -10.92 | 0.05 | air | asphere |
| 8 | 7.355 | 2.2 | 1.883 / 40.76 | element 4 |
| 9 | -8.823 | 0.5 | 1.90366 / 31.32 | element 5 |
| 10 | 3.9 | 1.65 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | -30.701 | 0.9 | 1.497 / 81.54 | element 6 |
| 13 | -422.356 | d13 | air | asphere |
| 14 | 29.42 | 2 | 1.85135 / 40.1 | element 7, asphere |
| 15 | -14.825 | d15 | air | asphere |
| 16 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.05758E-04 | -1.12252E-05 | 7.90775E-08 | 0 |
| 2 | 0 | 2.15817E-04 | -2.6306E-06 | -4.76639E-07 | 5.15438E-09 |
| 6 | 0 | -8.68109E-04 | -2.65511E-05 | -1.34727E-06 | 0 |
| 7 | 0 | 1.56167E-04 | -3.19277E-05 | -4.07166E-07 | 0 |
| 13 | 0 | 1.98305E-04 | -1.3164E-05 | 0 | 0 |
| 14 | 0 | 7.71052E-04 | 0 | 0 | 0 |
| 15 | 0 | 1.33872E-03 | -4.76756E-06 | 9.00844E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.855 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.39 | mm | 0.0136 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.61 | mm | 0.0109 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
