# Zoom lens, 17 elements, 4.429 to 523.001 mm, f/2.82 to 8.13

- lens: US12313826B2/example-11
- source: US12313826B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.429 to 523.001
- f_number: 2.82 to 8.13
- half_field_deg: 42.72 to 0.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 17 elements and 3 aspheric surfaces. The focal length
is 4.429 to 523.001 mm at f/2.82 to 8.13, with a half field of 42.72 to 0.43 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d26 | d29 | d32 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.429 | 2.82 | 42.718 | 0.75 | 80.493 | 2.275 | 14.58 | 6.065 | 0.5412 |
| 2 | 14.376 | 3.65 | 15.403 | 41.177 | 34.159 | 10.638 | 16.417 | 4.795 | 0.540842 |
| 3 | 523.001 | 8.128 | 0.4315 | 143.201 | 1.024 | 22.193 | 33.124 | 2.012 | 0.542029 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 825.93933 | 2.9 | 1.804 / 46.6 | element 1 |
| 2 | 112.39133 | 7.8 | 1.437 / 95.1 | element 2 |
| 3 | -453.66816 | 0.1 | air |  |
| 4 | 115.4917 | 6.3 | 1.49782 / 82.57 | element 3 |
| 5 | 9088.6642 | 0.1 | air |  |
| 6 | infinity | 0 | air |  |
| 7 | 133.81125 | 4.7 | 1.49782 / 82.57 | element 4 |
| 8 | 571.60343 | d8 | air |  |
| 9 | 55.85227 | 1.3 | 1.87071 / 40.73 | element 5 |
| 10 | 13.94864 | 7 | air |  |
| 11 | -32.19593 | 1.2 | 1.8042 / 46.5 | element 6 |
| 12 | 57.84873 | 0.1 | air |  |
| 13 | 28.64191 | 3.8 | 1.902 / 25.26 | element 7 |
| 14 | -70.26333 | 1.6 | air |  |
| 15 | -20.59922 | 1 | 1.68348 / 54.8 | element 8 |
| 16 | 39.38825 | 1.8 | 1.92286 / 20.88 | element 9 |
| 17 | 139.67089 | d17 | air |  |
| 18 | infinity | 0.6 | air | stop |
| 19 | infinity | 1.106 | air |  |
| 20 | 13.03513 | 4.1 | 1.4971 / 81.56 | element 10, asphere |
| 21 | -80.65458 | 2.8 | air | asphere |
| 22 | 26.48603 | 1.2 | 1.91082 / 35.25 | element 11 |
| 23 | 11.88277 | 2 | air |  |
| 24 | 14.86421 | 1.2 | 1.7725 / 49.62 | element 12 |
| 25 | 11.8736 | 3.6 | 1.49782 / 82.57 | element 13 |
| 26 | -35.53498 | d26 | air |  |
| 27 | 509.89664 | 1.2 | 1.53172 / 48.78 | element 14 |
| 28 | -22.32829 | 0.7 | 1.497 / 81.61 | element 15 |
| 29 | 17.44965 | d29 | air |  |
| 30 | 18.42875 | 2 | 1.58913 / 61.22 | element 16, asphere |
| 31 | -31.60931 | 0.6 | 1.7552 / 27.57 | element 17 |
| 32 | -241.53196 | d32 | air |  |
| 33 | infinity | 0.4 | 1.5168 / 63.88 |  |
| 34 | infinity | 0.7 | air |  |
| 35 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -3.21091E-05 | -8.68271E-08 | 0 |
| 21 | 0 | 3.10451E-05 | -2.93413E-08 | 7.5972E-10 |
| 30 | 0 | -1.73347E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.429 | mm | 0.0177 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.54 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.718 deg, position 1 | 3.35 | mm | 0.067 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 14.376 | mm | 0.0575 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.54 | mm | 0.00719 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 523.001 | mm | 2.09 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.54 | mm | 0.262 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
