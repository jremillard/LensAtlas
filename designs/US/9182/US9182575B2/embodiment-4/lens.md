# Zoom lens, 8 elements, 4.636 to 22.022 mm, f/2.9 to 6.12

- lens: US9182575B2/embodiment-4
- source: US9182575B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.636 to 22.022
- f_number: 2.9 to 6.12
- half_field_deg: 41.29 to 9.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 8 elements and 5 aspheric surfaces. The focal length is
4.636 to 22.022 mm at f/2.9 to 6.12, with a half field of 41.29 to 9.95 degrees. The table gives 3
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
| 1 | 4.6355 | 2.89659 | 41.291 | 15.054 | 4.736 | 2.382 | 0.831408 |
| 2 | 10.1748 | 4.46169 | 21.2335 | 4.438 | 9.521 | 3.604 | 0.83347 |
| 3 | 22.0218 | 6.12235 | 9.9497 | 0.3 | 23.418 | 2.978 | 0.688026 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.983 | 0.3 | 1.8047 / 41 | element 1, asphere |
| 2 | 4.86 | 2.122 | air | asphere |
| 3 | 9.188 | 1.454 | 2.00272 / 19.3 | element 2 |
| 4 | 15.842 | d4 | air |  |
| 5 | 5.806 | 1.19 | 1.80436 / 40.9 | element 3, asphere |
| 6 | 28.108 | 0.15 | air |  |
| 7 | 5.419 | 1.491 | 1.497 / 81.6 | element 4 |
| 8 | 23.254 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | 23.254 | 0.3 | 1.84666 / 23.8 | element 6 |
| 10 | 3.877 | 0.635 | air |  |
| 11 | 23.306 | 0.71 | 1.83481 / 42.7 | element 7 |
| 12 | -23.306 | 0.423 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 20.071 | 1.443 | 1.52996 / 55.8 | element 8, asphere |
| 15 | -38.109 | d15 | air | asphere |
| 16 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.6647E-05 | -1.47019E-06 | 1.64608E-07 | -3.66265E-09 | 1.71491E-11 | 3.69371E-13 | -4.12022E-15 |
| 2 | -0.743416 | 3.61467E-05 | -1.18123E-05 | 1.59746E-06 | -1.19135E-07 | 5.16044E-09 | -1.12667E-10 | 9.02143E-13 |
| 5 | 0 | -2.7401E-04 | -3.07773E-05 | 1.13844E-05 | -2.72034E-06 | 3.0931E-07 | -1.35981E-08 | 0 |
| 14 | 0 | -3.97245E-04 | -1.62382E-05 | 6.14516E-06 | -4.16218E-07 | 1.39981E-09 | 4.13302E-10 | -6.82361E-12 |
| 15 | 0 | -2.29091E-04 | -4.29717E-05 | 9.36646E-06 | -5.93566E-07 | 5.24991E-09 | 4.02615E-10 | -7.10074E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6355 | mm | 0.0185 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.83152 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.291 deg, position 1 | 3.614 | mm | 0.0723 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 10.1748 | mm | 0.0407 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.83371 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.2335 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 22.0218 | mm | 0.0881 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.68876 | mm | 0.011 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.9497 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
