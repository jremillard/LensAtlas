# Zoom lens, 14 elements, 21.63 to 67.55 mm, f/4.18 to 4.77

- lens: US12574644B2/example-5
- source: US12574644B2
- example: Example 5, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.63 to 67.55
- f_number: 4.18 to 4.77
- half_field_deg: 42.88 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 8 aspheric surfaces. The focal length is 21.63 to 67.55 mm at f/4.18 to 4.77, with a
half field of 42.88 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d10 | d13 | d20 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.63 | 4.18 | 42.875 | 0.8 | 12.98 | 10.52 | 3.3 | 4.09 | 17.58 |
| 2 | 40.25 | 4.18 | 28.24 | 16.24 | 5.41 | 3.53 | 3.22 | 15.06 | 26.02 |
| 3 | 67.55 | 4.77 | 17.75 | 23.5 | 2 | 0.8 | 2 | 10.44 | 60.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.347 | 5.24 | 1.497 / 81.6 | element 1 |
| 2 | -2061.281 | d2 | air |  |
| 3 | 78.344 | 1.3 | 1.70709 / 53.1 | element 2 |
| 4 | 15.539 | 9.93 | air |  |
| 5 | -89.663 | 1.51 | 1.5516 / 69.2 | element 3, asphere |
| 6 | 52.339 | 0.2 | air | asphere |
| 7 | 37.688 | 4.94 | 1.794 / 27.4 | element 4 |
| 8 | -387.566 | 2.01 | air |  |
| 9 | -26.758 | 1 | 1.59282 / 68.6 | element 5 |
| 10 | -1435.007 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 34.731 | 3.25 | 1.6935 / 53.2 | element 6, asphere |
| 13 | 828.669 | d13 | air | asphere |
| 14 | 22.965 | 1.3 | 1.95375 / 32.3 | element 7 |
| 15 | 15.599 | 12.42 | 1.497 / 81.6 | element 8 |
| 16 | -38.695 | 0.64 | air |  |
| 17 | infinity | 1 | 1.85451 / 25.2 | element 9 |
| 18 | 67.18 | 1.76 | air |  |
| 19 | 30.479 | 6.2 | 1.497 / 81.5 | element 10, asphere |
| 20 | -28.126 | d20 | air | asphere |
| 21 | -42.688 | 1.88 | 1.94595 / 18 | element 11 |
| 22 | -28.572 | 0.2 | air |  |
| 23 | -44.322 | 1 | 1.76802 / 49.2 | element 12, asphere |
| 24 | 31.74 | d24 | air | asphere |
| 25 | 65.955 | 2.31 | 1.59349 / 67 | element 13 |
| 26 | 274.814 | 6.19 | air |  |
| 27 | -31.029 | 1 | 1.8042 / 46.5 | element 14 |
| 28 | -38.18 | d28 | air |  |
| 29 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 3.17953E-05 | -3.18674E-07 | 2.33673E-09 | -7.88411E-12 | -1.80336E-14 |
| 6 | 0 | 1.6846E-05 | -3.53212E-07 | 2.39446E-09 | -7.99465E-12 | -1.57217E-14 |
| 12 | 0 | -1.53606E-06 | 2.24564E-08 | -7.45815E-12 | 1.00499E-12 | 0 |
| 13 | 0 | 8.6202E-06 | 3.60805E-08 | -6.3401E-11 | 1.35691E-12 | 0 |
| 19 | 0 | -2.24165E-05 | -3.23444E-08 | 1.07854E-10 | -2.09419E-12 | 1.00104E-14 |
| 20 | 0 | 1.80445E-05 | -6.6473E-08 | -4.48916E-11 | -7.26821E-13 | 4.37272E-15 |
| 23 | 0 | -4.42641E-07 | -6.70181E-08 | 2.03049E-11 | 0 | 0 |
| 24 | 0 | -5.55904E-07 | -3.95789E-08 | 3.49027E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.63 | mm | 0.0865 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.875 deg, position 1 | 20.08 | mm | 0.402 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 40.25 | mm | 0.161 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.24 deg, position 2 | 21.62 | mm | 0.432 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.75 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful value** `ih_1` (calculated 17.7024): the printed height is that without distortion.
