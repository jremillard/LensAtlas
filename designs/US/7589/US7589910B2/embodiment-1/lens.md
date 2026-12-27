# Zoom lens, 11 elements, 5.2 to 15 mm

- lens: US7589910B2/embodiment-1
- source: US7589910B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 15
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and personal digital
assistant". It has 11 elements and 3 aspheric surfaces. The focal length is 5.2 to 15 mm. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | not given | not given | 21.349 | 3.669 | 4.009 | 0.600023 |
| 2 | 8.83 | not given | not given | 7.868 | 7.448 | 4.883 | 0.600235 |
| 3 | 15 | not given | not given | 1.825 | 17.837 | 2.771 | 0.600069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.422 | 1.6 | 1.7331 / 48.89 | element 1 |
| 2 | 9.225 | 4.11 | air |  |
| 3 | -180.153 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 11.584 | 4.1 | air |  |
| 5 | 20.498 | 3.55 | 1.801 / 34.97 | element 3 |
| 6 | -34.36 | 1 | 1.757 / 47.82 | element 4 |
| 7 | 232.236 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 8.821 | 1.56 | 1.7725 / 49.6 | element 5, asphere |
| 10 | 22.899 | 0.1 | air |  |
| 11 | 7.072 | 1.45 | 1.8044 / 39.59 | element 6 |
| 12 | 11.355 | 0.7 | 1.801 / 34.97 | element 7 |
| 13 | 3.897 | 2.25 | 1.48749 / 70.24 | element 8 |
| 14 | 6.572 | 0.33 | air |  |
| 15 | 11.142 | 0.6 | 1.7495 / 35.28 | element 9 |
| 16 | 4.205 | 2.13 | 1.497 / 81.54 | element 10 |
| 17 | -100 | d17 | air | asphere |
| 18 | 12.952 | 2.5 | 1.43875 / 94.94 | element 11 |
| 19 | -153.191 | d19 | air | asphere |
| 20 | infinity | 1.24 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -7.05273E-05 | 5.04003E-07 | -6.78678E-08 | 1.47308E-09 |
| 17 | 0 | 4.43634E-05 | 1.20686E-05 | -4.69301E-06 | 1.28473E-07 |
| 19 | 0 | 6.54212E-05 | -8.10291E-06 | 1.9832E-09 | -2.19065E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.83 | mm | 0.0353 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
