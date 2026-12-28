# Zoom lens, 8 elements, 5.1 to 49.26 mm, f/3.35 to 5

- lens: US7643219B2/example-3
- source: US7643219B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.1 to 49.26
- f_number: 3.35 to 5
- half_field_deg: 40.57 to 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 7 aspheric surfaces. The focal length is 5.1 to 49.26 mm at f/3.35
to 5, with a half field of 40.57 to 4.22 degrees. The table gives 5 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.35 | 40.57 | 0.3 | 13.26 | 4.26 | 7.391386 |
| 2 | 7.86 | 3.79 | 24.95 | 4.74 | 9.88 | 6.23 | 7.596386 |
| 3 | 17.01 | 5.23 | 12.035 | 9.73 | 5.41 | 13.75 | 6.902541 |
| 4 | 17.01 | 5.23 | 12.035 | 9.73 | 5.41 | 13.75 | 6.902541 |
| 5 | 49.26 | 5 | 4.225 | 22.08 | 1.46 | 13.69 | 4.93462 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.257 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 18.209 | 3.85 | 1.497 / 81.54 | element 2 |
| 3 | -66.917 | d3 | air | asphere |
| 4 | -22.219 | 0.8 | 1.76802 / 49.24 | element 3, asphere |
| 5 | 5.481 | 1.89 | air | asphere |
| 6 | 74.445 | 1.6 | 1.94595 / 17.98 | element 4 |
| 7 | -23.299 | 0.6 | 1.76802 / 49.24 | element 5 |
| 8 | 215.699 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 4.226 | 2.35 | 1.497 / 81.54 | element 6, asphere |
| 11 | -16.223 | 0.1 | air | asphere |
| 12 | 5.044 | 0.7 | 2.0017 / 20.64 | element 7 |
| 13 | 3.439 | d13 | air | asphere |
| 14 | -21.102 | 1.6 | 1.51825 / 64.14 | element 8 |
| 15 | -8.879 | d15 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.43757E-05 | -1.3613E-08 | 0 | 0 |
| 4 | 0 | 1.21703E-03 | -5.46492E-05 | 1.04169E-06 | -7.77129E-09 |
| 5 | 0 | 1.04613E-03 | 3.25777E-05 | -2.65926E-06 | -1.84775E-08 |
| 8 | 0 | -4.17728E-04 | -2.92962E-05 | 4.40061E-07 | -4.99489E-09 |
| 10 | 0 | -1.10207E-03 | -2.77492E-05 | -3.77816E-06 | -7.30453E-08 |
| 11 | 0 | 9.87282E-04 | -6.65232E-05 | 2.56751E-06 | -2.7458E-08 |
| 13 | 0 | -1.52619E-05 | 8.16567E-05 | 0 | 0 |
| 15 | -2.836 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.57 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 7.86 | mm | 0.0314 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.01 | mm | 0.068 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 17.01 | mm | 0.068 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 49.26 | mm | 0.197 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
