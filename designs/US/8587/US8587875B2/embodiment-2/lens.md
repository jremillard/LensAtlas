# Zoom lens, 7 elements, 5.15 to 20.7 mm, f/2.71 to 6.22

- lens: US8587875B2/embodiment-2
- source: US8587875B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 20.7
- f_number: 2.71 to 6.22
- half_field_deg: 38.56 to 10.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 7 elements and 4 aspheric surfaces. The focal length is 5.15 to
20.7 mm at f/2.71 to 6.22, with a half field of 38.56 to 10.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.71 | 38.56 | 13.0216 | 4.6767 | 0.599827 |
| 2 | 10.3 | 3.87 | 20.77 | 4.9599 | 10.0409 | 0.599673 |
| 3 | 20.7 | 6.22 | 10.62 | 0.9095 | 20.8735 | 0.599325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.3692 | 0.9 | 1.80139 / 45.46 | element 1, asphere |
| 2 | 4.2913 | 2.3 | air | asphere |
| 3 | 7.6279 | 1.75 | 1.80809 / 22.79 | element 2 |
| 4 | 13.1294 | d4 | air |  |
| 5 | infinity | -0.4 | air | stop |
| 6 | 6.212 | 1.4 | 1.78676 / 45.19 | element 3, asphere |
| 7 | 70.7134 | 0.1 | air | asphere |
| 8 | 4.856 | 1.6 | 1.755 / 52.29 | element 4 |
| 9 | infinity | 0.4 | 2.0033 / 28.27 | element 5 |
| 10 | 3.3761 | 0.65 | air |  |
| 11 | 20.0864 | 1.3 | 1.5327 / 56.19 | element 6 |
| 12 | -14.2963 | d12 | air |  |
| 13 | 19.4357 | 1.5 | 1.62299 / 58.22 | element 7 |
| 14 | -38.2788 | 1.7484 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.12 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -28.7837 | 6.1239E-05 | 0 | 0 | 0 |
| 2 | -0.8679 | 2.4292E-04 | 1.1684E-05 | -1.3127E-07 | 5.0183E-09 |
| 6 | -0.7172 | 1.8073E-04 | -1.301E-06 | 0 | 0 |
| 7 | -45.5246 | 4.6404E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.56 deg, position 1 | 3.9 | mm | 0.078 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 20.7 | mm | 0.0828 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
