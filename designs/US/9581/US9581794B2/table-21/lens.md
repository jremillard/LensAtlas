# Zoom lens, 10 elements, 5.5 to 63.26 mm, f/2.89 to 5.35

- lens: US9581794B2/table-21
- source: US9581794B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 63.26
- f_number: 2.89 to 5.35
- half_field_deg: 40.35 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Zoom lens system". It has 10 elements and 6
aspheric surfaces. The focal length is 5.5 to 63.26 mm at f/2.89 to 5.35, with a half field of 40.35
to 4.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.89 | 40.35 | 1.17 | 21.36 | 3.6 | 4.75 | 1.145325 |
| 2 | 19.1 | 4.6 | 13.6 | 11.19 | 5.46 | 6.98 | 11.95 | 1.148674 |
| 3 | 63.26 | 5.35 | 4.14 | 33.66 | 0.55 | 14.37 | 9.84 | 1.225333 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.688 | 1 | 1.95375 / 32.32 | element 1 |
| 2 | 19.39 | 0.47 | air |  |
| 3 | 19.724 | 4.03 | 1.58913 / 61.25 | element 2 |
| 4 | -148.353 | d4 | air |  |
| 5 | -149.119 | 0.7 | 1.83481 / 42.72 | element 3 |
| 6 | 7.632 | 2.84 | air |  |
| 7 | -27.93 | 0.75 | 1.54358 / 55.71 | element 4, asphere |
| 8 | 12.19 | 0.1 | air | asphere |
| 9 | 11.572 | 2.44 | 1.92119 / 23.96 | element 5 |
| 10 | 75.516 | d10 | air |  |
| 11 | infinity | 0.6 | air | stop in the patent, stop |
| 12 | 7.804 | 1.27 | 1.6968 / 55.46 | 11 in the patent, element 6 |
| 13 | 24.96 | 0.1 | air | 12 in the patent |
| 14 | 6.724 | 2.24 | 1.59349 / 67 | 13 in the patent, element 7 |
| 15 | 42.148 | 1.48 | 1.90366 / 31.32 | 14 in the patent, element 8 |
| 16 | 4.596 | 0.4 | air | 15 in the patent |
| 17 | 4.848 | 1.51 | 1.54358 / 55.71 | 16 in the patent, element 9, asphere |
| 18 | 15.247 | d18 | air | 17 in the patent, asphere |
| 19 | 19.176 | 2.3 | 1.54358 / 55.71 | 18 in the patent, element 10, asphere |
| 20 | 76.335 | d20 | air | 19 in the patent, asphere |
| 21 | infinity | 0.8 | 1.5168 / 64.2 | 20 in the patent |
| 22 | infinity | d22 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -2.81871E-04 | -5.11247E-06 | 1.83318E-07 |
| 8 | 0 | -2.96462E-04 | 1.19054E-06 | 1.27619E-07 |
| 17 | 0 | 2.88811E-04 | -2.01055E-05 | 4.61166E-06 |
| 18 | 0 | 1.95044E-03 | 1.39324E-05 | 9.3221E-06 |
| 19 | 0 | -1.0879E-04 | -1.71692E-06 | 0 |
| 20 | 0 | -1.40369E-04 | -3.21016E-06 | 1.01744E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.15 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.35 deg, position 1 | 3.79 | mm | 0.0758 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 19.1 | mm | 0.0764 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.15 | mm | 0.00955 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.6 deg, position 2 | 4.63 | mm | 0.0926 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 63.26 | mm | 0.253 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.15 | mm | 0.0316 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.14 deg, position 3 | 4.63 | mm | 0.0926 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, thicknesses.
- The long focal length d4 is misprinted as 33.60 and read as 33.66, which gives the printed total
  length, focal length and back focus.
