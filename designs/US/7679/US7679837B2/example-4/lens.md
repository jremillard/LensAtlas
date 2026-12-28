# Zoom lens, 15 elements, 4.76 to 114.24 mm, f/2.88 to 4.42

- lens: US7679837B2/example-4
- source: US7679837B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 114.24
- f_number: 2.88 to 4.42
- half_field_deg: 38.58 to 1.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, image pickup device,
and digital apparatus". It has 15 elements and 6 aspheric surfaces. The focal length is 4.76 to
114.24 mm at f/2.88 to 4.42, with a half field of 38.58 to 1.76 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 2.88 | 38.5795 | 0.7 | 24.392 | 2.992 | 2.626 | 0.596412 |
| 2 | 23.324 | 3.834 | 8.6365 | 17.695 | 3.181 | 22.045 | 14.982 | 0.59086 |
| 3 | 114.24 | 4.422 | 1.756 | 52.835 | 2 | 25.218 | 2.5 | 0.591675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.356 | 1.6 | 1.8045 / 39.6 | element 1 |
| 2 | 45.438 | 5.73 | 1.497 / 81.6 | element 2 |
| 3 | -259.67 | 0.1 | air |  |
| 4 | 42.109 | 4.291 | 1.497 / 81.6 | element 3 |
| 5 | 216.139 | d5 | air |  |
| 6 | 37.515 | 1.014 | 1.80518 / 25.5 | element 4 |
| 7 | 9.265 | 3.926 | air |  |
| 8 | 134.57 | 1 | 1.80518 / 25.5 | element 5 |
| 9 | 19.219 | 3.386 | air |  |
| 10 | -14.598 | 0.801 | 1.56883 / 56 | element 6 |
| 11 | 13.367 | 3.332 | 1.84666 / 23.8 | element 7 |
| 12 | -19.256 | 1.886 | air |  |
| 13 | -9.871 | 0.8 | 1.58913 / 61.2 | element 8, asphere |
| 14 | -31.794 | d14 | air |  |
| 15 | infinity | 1.3 | air | stop |
| 16 | 8.602 | 3.971 | 1.58913 / 61.2 | element 9, asphere |
| 17 | 214.849 | 0.1 | air |  |
| 18 | 17.252 | 5.333 | 1.497 / 81.6 | element 10 |
| 19 | -7.5 | 2.615 | 1.90366 / 31.3 | element 11 |
| 20 | -122.455 | 2.284 | air |  |
| 21 | 23.203 | 2.406 | 1.53048 / 55.7 | element 12, asphere |
| 22 | 20.704 | d22 | air | asphere |
| 23 | 35.111 | 2.323 | 1.5168 / 64.2 | element 13 |
| 24 | -14.879 | 1 | 1.92286 / 20.9 | element 14 |
| 25 | -19.321 | d25 | air |  |
| 26 | -10.906 | 1.15 | 1.6028 / 28.3 | element 15, asphere |
| 27 | -10.351 | 0.3 | air | asphere |
| 28 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.1 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 2.3475E-05 | -2.3434E-07 | 1.0334E-08 | -4.2607E-11 |
| 16 | 0 | -3.9975E-05 | 5.433E-07 | -1.7529E-08 | 3.5485E-10 |
| 21 | 0 | -9.4971E-04 | -1.7946E-05 | -2.8027E-07 | -2.6674E-09 |
| 22 | 0 | -4.8964E-04 | -1.4059E-05 | 6.7553E-08 | 6.1306E-09 |
| 26 | 0 | 5.5693E-05 | 1.6545E-04 | -1.0783E-05 | 1.9788E-07 |
| 27 | 0 | 3.1217E-04 | 2.404E-04 | -1.5976E-05 | 2.9153E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5795 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 23.324 | mm | 0.0933 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.6365 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 114.24 | mm | 0.457 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.756 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
