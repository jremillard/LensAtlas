# Zoom lens, 12 elements, 12.249 to 58.644 mm, f/3.9 to 6.1

- lens: US9052496B2/example-1
- source: US9052496B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.249 to 58.644
- f_number: 3.9 to 6.1
- half_field_deg: 42.5 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS IMAGING CORP. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 10 aspheric surfaces. The focal length is 12.249 to 58.644 mm at f/3.9
to 6.1, with a half field of 42.5 to 10.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.249 | 3.9 | 42.5 | 0.5 | 4.365 | 3.766 | 1.2 | 3.906 |
| 2 | 25.475 | 5.5 | 23.05 | 9.296 | 3.509 | 1 | 2.437 | 16.11 |
| 3 | 58.644 | 6.1 | 10.5 | 25.013 | 1 | 1 | 4.047 | 24.177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.695 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 34.063 | 4.9 | 1.618 / 63.33 | element 2 |
| 3 | 165.037 | 0.1 | air |  |
| 4 | 41.121 | 3.3 | 1.603 / 65.44 | element 3 |
| 5 | 102.492 | d5 | air |  |
| 6 | 36.874 | 1.2 | 1.883 / 40.76 | element 4 |
| 7 | 7.454 | 4.653 | air |  |
| 8 | -12.567 | 1 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 32.827 | 0.1 | air | asphere |
| 10 | 41.935 | 1.9 | 1.94595 / 17.98 | element 6 |
| 11 | -39.659 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.367 | 2.936 | 1.59201 / 67.02 | element 7, asphere |
| 14 | 71.488 | 0.1 | air | asphere |
| 15 | 12.079 | 5.248 | 1.497 / 81.54 | element 8 |
| 16 | -8.796 | 0.7 | 1.90366 / 31.32 | element 9 |
| 17 | -177.565 | 0.1 | air |  |
| 18 | 24.703 | 1.6 | 1.6935 / 53.18 | element 10, asphere |
| 19 | -66.287 | d19 | air | asphere |
| 20 | -34.654 | 0.8 | 1.53071 / 55.69 | element 11, asphere |
| 21 | 33.314 | d21 | air | asphere |
| 22 | -67.05 | 4.46 | 1.53071 / 55.69 | element 12, asphere |
| 23 | -17.496 | 13.847 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -8.937E-04 | 4.4139E-05 | -1.6958E-06 | 3.3206E-08 |
| 9 | 0 | -8.6521E-04 | 4.723E-05 | -1.879E-06 | 3.9393E-08 |
| 13 | 0 | -2.2E-05 | -8.4302E-07 | -1.4E-08 | 3.6867E-10 |
| 14 | 0 | -6.1483E-05 | -2.8928E-06 | -4.6937E-08 | 1.1518E-09 |
| 18 | 0 | -7.1544E-05 | -5.0995E-06 | -7.6392E-08 | -2.8439E-09 |
| 19 | 0 | 4.6268E-04 | 1.919E-06 | -8.307E-08 | -2.6743E-11 |
| 20 | 0 | 4.1877E-04 | -7.3611E-06 | -3.2351E-07 | 7.1729E-09 |
| 21 | 0 | 4.6187E-04 | -9.6978E-06 | -2.4869E-07 | 6.425E-09 |
| 22 | 0 | 2.1271E-05 | -1.1901E-07 | 4.1202E-09 | -2.992E-11 |
| 23 | 0 | 4.9454E-05 | -3.7779E-07 | 6.817E-09 | -3.5156E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.249 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.847 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5 deg, position 1 | 10.08 | mm | 0.202 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 25.475 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.847 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 58.644 | mm | 0.235 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.847 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
