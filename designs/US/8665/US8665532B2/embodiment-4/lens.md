# Zoom lens, 11 elements, 5.175 to 38.996 mm, f/3.27 to 6.13

- lens: US8665532B2/embodiment-4
- source: US8665532B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.175 to 38.996
- f_number: 3.27 to 6.13
- half_field_deg: 39.73 to 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 6 aspheric surfaces. The focal length is 5.175 to 38.996 mm at f/3.27 to
6.13, with a half field of 39.73 to 5.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1746 | 3.27449 | 39.7293 | 0.3 | 14.0819 | 5.4812 | 2.6162 | 0.583028 |
| 2 | 14.2158 | 4.4312 | 15.4738 | 6.8326 | 4.5756 | 7.8806 | 5.5913 | 0.56305 |
| 3 | 38.9965 | 6.13257 | 5.5996 | 14.14 | 0.3503 | 17.1145 | 3.051 | 0.536266 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3656 | 0.5 | 1.92286 / 20.9 | element 1 |
| 2 | 11.5561 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 11.5561 | 3.0164 | 1.70154 / 41.1 | element 3 |
| 4 | 162.6191 | d4 | air |  |
| 5 | 158.8008 | 0.3 | 1.8047 / 41 | element 4, asphere |
| 6 | 5.5752 | 2.8679 | air | asphere |
| 7 | -12.4487 | 0.4 | 1.7725 / 49.6 | element 5 |
| 8 | -2628.4767 | 0.15 | air |  |
| 9 | 16.1272 | 0.9622 | 1.94595 / 18 | element 6 |
| 10 | 934.2015 | d10 | air |  |
| 11 | infinity | 0.625 | air | stop |
| 12 | 5.4533 | 2.7367 | 1.51776 / 69.9 | element 7, asphere |
| 13 | -14.0462 | 0.15 | air | asphere |
| 14 | 5.1944 | 1.6248 | 1.6968 / 55.5 | element 8 |
| 15 | -173.7124 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -173.7124 | 0.3 | 1.90366 / 31.3 | element 10 |
| 17 | 3.8385 | d17 | air |  |
| 18 | 9.6605 | 1.3213 | 1.5441 / 56.1 | element 11, asphere |
| 19 | 25.7303 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 2.42181E-04 | -3.85749E-06 | 1.1042E-08 | 0 | 0 |
| 6 | 0 | 1.93586E-04 | 9.26366E-07 | 1.44904E-06 | -6.6425E-08 | 1.17457E-09 |
| 12 | 0 | -1.92502E-04 | 6.29467E-06 | 5.69133E-06 | -1.55884E-07 | 0 |
| 13 | 0 | 1.11837E-03 | 3.77708E-05 | 3.76088E-06 | 2.734E-07 | 0 |
| 18 | 0 | -7.3607E-04 | 7.42127E-05 | -5.78154E-06 | 1.59205E-07 | -1.99102E-09 |
| 19 | 0 | -8.06576E-04 | 7.40302E-05 | -5.31681E-06 | 9.49137E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1746 | mm | 0.0207 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.58293 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7293 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 14.2158 | mm | 0.0569 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.56285 | mm | 0.00711 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.4738 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 38.9965 | mm | 0.156 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53571 | mm | 0.0195 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.5996 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
