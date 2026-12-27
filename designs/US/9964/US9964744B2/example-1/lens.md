# Zoom lens, 8 elements, 14.24 to 41.18 mm, f/3.6 to 5.73

- lens: US9964744B2/example-1
- source: US9964744B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.24 to 41.18
- f_number: 3.6 to 5.73
- half_field_deg: 41.2 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 14.24 to 41.18 mm at f/3.6 to
5.73, with a half field of 41.2 to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.24 | 3.598 | 41.2 | 17.597 | 2.236 | 7.838 | 14.432853 |
| 2 | 24.25 | 4.422 | 24.6 | 7.338 | 5.33 | 12.558 | 14.433924 |
| 3 | 41.18 | 5.731 | 14.7 | 0.5 | 11.119 | 15.909 | 14.435682 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.702 | 0.8 | 1.6968 / 55.53 | element 1 |
| 2 | 11.606 | 3.422 | air |  |
| 3 | -88.327 | 0.7 | 1.497 / 81.54 | element 2 |
| 4 | 27.506 | 0.2 | air |  |
| 5 | 15.778 | 1.914 | 1.63493 / 23.9 | element 3, asphere |
| 6 | 31.865 | d6 | air | asphere |
| 7 | 10.795 | 2.116 | 1.80139 / 45.45 | element 4, asphere |
| 8 | 113.014 | 0.849 | air | asphere |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 28.817 | 0.4 | 1.90366 / 31.32 | element 5 |
| 12 | 7.1 | 3.5 | 1.59201 / 67.02 | element 6 |
| 13 | -24.966 | 0 | air | asphere |
| 14 | infinity | d14 | air |  |
| 15 | -171.145 | 0.6 | 1.53071 / 55.69 | element 7, asphere |
| 16 | 11.052 | d16 | air | asphere |
| 17 | -97.09 | 3.574 | 1.76802 / 49.24 | element 8, asphere |
| 18 | -20.177 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.1884E-05 | -2.7042E-07 | 1.4238E-08 | -4.0588E-10 |
| 6 | 0 | -9.9349E-05 | 4.2182E-07 | -6.1084E-09 | -2.2166E-10 |
| 7 | 0 | 4.2062E-05 | -5.7246E-07 | 7.1083E-08 | -1.2063E-09 |
| 8 | 0 | 1.6242E-04 | -1.7979E-06 | 1.0048E-07 | -2.0625E-09 |
| 13 | 0 | 3.4943E-05 | 2.8257E-06 | -7.7626E-08 | 4.272E-09 |
| 15 | 0 | 5.114E-04 | -3.3672E-05 | 1.0216E-06 | -1.381E-08 |
| 16 | 0 | 5.763E-04 | -3.2837E-05 | 8.6468E-07 | -1.0733E-08 |
| 17 | 0 | -3.8824E-05 | 7.4513E-07 | -2.1479E-09 | -1.0307E-11 |
| 18 | 0 | -2.5322E-05 | 2.0336E-07 | 3.7625E-09 | -2.9594E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.24 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.435 | mm | 0.0577 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.2 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.435 | mm | 0.0577 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.18 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.435 | mm | 0.0577 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
