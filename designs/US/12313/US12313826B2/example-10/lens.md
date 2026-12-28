# Zoom lens, 13 elements, 4.432 to 145.611 mm, f/3.57 to 7.43

- lens: US12313826B2/example-10
- source: US12313826B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.432 to 145.611
- f_number: 3.57 to 7.43
- half_field_deg: 42.5 to 1.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 13 elements and 3 aspheric surfaces. The focal length
is 4.432 to 145.611 mm at f/3.57 to 7.43, with a half field of 42.5 to 1.52 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.432 | 3.567 | 42.5005 | 0.278 | 26.913 | 2.982 | 9.275 | 0.39986 |
| 2 | 10.612 | 4.361 | 20.084 | 10.454 | 13.53 | 8.797 | 7.435 | 0.399575 |
| 3 | 145.611 | 7.435 | 1.5215 | 39.97 | 1.598 | 15.299 | 14.504 | 0.399878 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.43988 | 0.95 | 1.801 / 34.92 | element 1 |
| 2 | 36.00812 | 3.75 | 1.497 / 81.73 | element 2 |
| 3 | -149.2042 | 0.1 | air |  |
| 4 | 34.83218 | 2.65 | 1.603 / 65.44 | element 3 |
| 5 | 280.45373 | d5 | air |  |
| 6 | 60.18046 | 0.5 | 1.62731 / 59.3 | element 4 |
| 7 | 6.3055 | 3.715 | air |  |
| 8 | -12.51258 | 0.55 | 1.90366 / 31.31 | element 5 |
| 9 | 30.14088 | 0.1 | air |  |
| 10 | 15.65323 | 2.4 | 1.92286 / 20.88 | element 6 |
| 11 | -15.92321 | 0.4 | air |  |
| 12 | -10.4799 | 0.55 | 1.8061 / 40.97 | element 7 |
| 13 | -89.27818 | d13 | air |  |
| 14 | infinity | 0.7 | air | stop |
| 15 | 7.22087 | 2.2 | 1.4971 / 81.56 | element 8, asphere |
| 16 | -25.69859 | 0.1 | air | asphere |
| 17 | 9.11323 | 2.2 | 1.53172 / 48.78 | element 9 |
| 18 | 75.26227 | 0.4 | 1.91082 / 35.25 | element 10 |
| 19 | 6.37325 | 0.65 | air |  |
| 20 | 14.90902 | 1.7 | 1.497 / 81.73 | element 11 |
| 21 | -16.93987 | d21 | air |  |
| 22 | 18.44495 | 0.6 | 1.497 / 81.73 | element 12 |
| 23 | 6.77356 | d23 | air |  |
| 24 | 11.5 | 2.2 | 1.53113 / 55.75 | element 13, asphere |
| 25 | -35.52133 | 0.6 | air |  |
| 26 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 27 | infinity | 0.45 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -2.173 | 4.612E-04 | -1.72721E-06 | 0 |
| 16 | 0 | 1.73828E-04 | 8.92317E-07 | -5.35697E-08 |
| 24 | 1.877 | -1.20577E-04 | 2.62458E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.432 | mm | 0.0177 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5005 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 10.612 | mm | 0.0424 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 145.611 | mm | 0.582 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.0728 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
