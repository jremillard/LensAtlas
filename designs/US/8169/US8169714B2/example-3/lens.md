# Zoom lens, 11 elements, 9.18 to 17.64 mm, f/4.08 to 5.77

- lens: US8169714B2/example-3
- source: US8169714B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.18 to 17.64
- f_number: 4.08 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens system and image pickup
apparatus using the same". It has 11 elements and 5 aspheric surfaces. The focal length is 9.18 to
17.64 mm at f/4.08 to 5.77. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 9.18 | 4.08 | not given | 22.709 | 18.279 |
| 2 | 17.64 | 5.77 | not given | 1.5 | 31.037 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270 | 2.5 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 9.581 | 7.868 | air | asphere |
| 3 | -29.53 | 1.9 | 1.5831 / 59.38 | element 2, asphere |
| 4 | 131.709 | 1.679 | air | asphere |
| 5 | 23.237 | 3.55 | 1.8052 / 25.42 | element 3 |
| 6 | 199.46 | d6 | air |  |
| 7 | 91.294 | 1.94 | 1.5508 / 50.02 | element 4 |
| 8 | -54.84 | 3.883 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 16.352 | 3.235 | 1.6983 / 45.38 | element 5 |
| 11 | -502.856 | 0.2 | air |  |
| 12 | 95.47 | 5.375 | 1.4875 / 70.23 | element 6 |
| 13 | -22.204 | 0.9 | 1.9037 / 31.32 | element 7 |
| 14 | 14.744 | 5.608 | 1.497 / 81.54 | element 8 |
| 15 | -25.369 | 0.2 | air |  |
| 16 | 882.016 | 3.758 | 1.6129 / 37 | element 9 |
| 17 | -11.915 | 1.1 | 1.883 / 40.76 | element 10 |
| 18 | 29.134 | 0.35 | air |  |
| 19 | 21.255 | 5.2 | 1.5825 / 59.32 | element 11 |
| 20 | -17.042 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 207.6 | 2.493E-05 | -1.316E-07 | 4.345E-10 | -5.985E-13 | 0 |
| 2 | -0.859 | -4.46E-05 | 1.766E-07 | -5.948E-09 | 3.483E-11 | -7.197E-14 |
| 3 | -0.1445 | -3.773E-06 | 1.829E-07 | 2.361E-10 | -1.848E-12 | 0 |
| 4 | 0 | 8.459E-05 | 4.913E-07 | 6.382E-10 | -3.051E-12 | 0 |
| 20 | -1.277 | 4.148E-06 | 4.384E-08 | 2.274E-09 | 2.946E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.18 | mm | 0.0367 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.279 | mm | 0.0731 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17.64 | mm | 0.0706 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.037 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
