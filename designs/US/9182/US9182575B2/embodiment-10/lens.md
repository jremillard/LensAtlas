# Zoom lens, 8 elements, 4.659 to 22.119 mm, f/2.91 to 6.13

- lens: US9182575B2/embodiment-10
- source: US9182575B2
- example: Embodiment 10, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.659 to 22.119
- f_number: 2.91 to 6.13
- half_field_deg: 41.01 to 9.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 8 elements and 5 aspheric surfaces. The focal length is
4.659 to 22.119 mm at f/2.91 to 6.13, with a half field of 41.01 to 9.96 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.6588 | 2.90561 | 41.009 | 14.7264 | 4.9288 | 2.2595 | 0.725801 |
| 2 | 10.15 | 4.46552 | 21.3536 | 4.2856 | 9.6091 | 3.6533 | 0.732536 |
| 3 | 22.1189 | 6.13304 | 9.9582 | 0.3 | 24.0017 | 2.9833 | 0.655381 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.766 | 0.3 | 1.8047 / 41 | element 1, asphere |
| 2 | 4.626 | 1.943 | air | asphere |
| 3 | 8.929 | 1.504 | 2.0196 / 21.5 | element 2 |
| 4 | 16.941 | d4 | air |  |
| 5 | 5.7 | 1.196 | 1.80359 / 40.8 | element 3, asphere |
| 6 | 27.403 | 0.15 | air |  |
| 7 | 5.358 | 1.533 | 1.497 / 81.6 | element 4 |
| 8 | 23.321 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | 23.321 | 0.3 | 1.84666 / 23.8 | element 6 |
| 10 | 3.774 | 0.635 | air |  |
| 11 | 23.146 | 0.7 | 1.83481 / 42.7 | element 7 |
| 12 | -23.146 | 0.448 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 16.735 | 1.362 | 1.51845 / 70 | element 8, asphere |
| 15 | -35.046 | d15 | air | asphere |
| 16 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.96052E-05 | -5.44364E-06 | 1.84959E-07 | -1.85294E-09 | 0 | 0 | 0 |
| 2 | -0.701947 | -6.24141E-06 | -1.63099E-05 | 1.31846E-06 | -1.11371E-07 | 5.01378E-09 | -9.87969E-11 | 5.64359E-13 |
| 5 | 0 | -2.75821E-04 | -3.29535E-05 | 8.16234E-06 | -1.41592E-06 | 1.1237E-07 | -3.21408E-09 | 0 |
| 14 | 0 | -1.38176E-05 | -6.21437E-05 | 9.32874E-06 | -5.46078E-07 | 9.60122E-09 | 0 | 0 |
| 15 | 0 | 2.21664E-04 | -1.07372E-04 | 1.35168E-05 | -7.2881E-07 | 1.26395E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6588 | mm | 0.0186 | printed | TABLE-US-00029 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.72591 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.009 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 10.15 | mm | 0.0406 | printed | TABLE-US-00029 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.73278 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.3536 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 22.1189 | mm | 0.0885 | printed | TABLE-US-00029 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.65613 | mm | 0.0111 | printed | TABLE-US-00029 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.9582 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
