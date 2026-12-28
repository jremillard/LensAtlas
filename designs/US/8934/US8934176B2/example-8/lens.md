# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.31 to 5.78

- lens: US8934176B2/example-8
- source: US8934176B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.31 to 5.78
- half_field_deg: 38.8 to 15.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 10 elements and 3 aspheric surfaces. The focal length is 10.3
to 29.1 mm at f/3.31 to 5.78, with a half field of 38.8 to 15.26 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 |
|---|---|---|---|---|---|
| 1 | 10.3 | 3.31 | 38.795 | 23.502 | 18.729421 |
| 2 | 17.3 | 4.22 | 24.825 | 9.518 | 26.440258 |
| 3 | 29.1 | 5.78 | 15.26 | 1.1743 | 39.437502 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6779 | 1.3 | 1.85135 / 40.1 | element 1 |
| 2 | 7.8525 | 7.25 | air | asphere |
| 3 | -94.6821 | 1 | 1.83481 / 42.72 | element 2 |
| 4 | 34.1506 | 0.31 | air |  |
| 5 | 18.6651 | 2.51 | 1.86074 / 23.06 | element 3 |
| 6 | 78.9142 | d6 | air |  |
| 7 | 18.1125 | 1.3 | 1.83441 / 37.28 | element 4, asphere |
| 8 | 12.2772 | 1.76 | 1.59319 / 67.87 | element 5 |
| 9 | -2494.0282 | 3.99 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 23.3375 | 1.67 | 1.744 / 44.78 | element 6 |
| 12 | -19.5626 | 1 | 1.6727 / 32.11 | element 7 |
| 13 | -219.6865 | 2.59 | air |  |
| 14 | 106.9379 | 1.53 | 1.80486 / 24.73 | element 8 |
| 15 | 28.0039 | 1.36 | air |  |
| 16 | 352.0524 | 0.83 | 1.79952 / 42.24 | element 9 |
| 17 | 10.0128 | 2.17 | 1.6935 / 53.2 | element 10 |
| 18 | -38.1016 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.354 | 1.2719E-05 | 5.3251E-07 | -4.7392E-09 | 4.5963E-11 |
| 7 | -2.0893 | 3.0467E-05 | 9.8555E-08 | -1.0556E-08 | 2.2926E-10 |
| 18 | 0 | 6.6102E-05 | 5.9125E-08 | 3.8159E-08 | -1.1681E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.7255 | mm | 0.0749 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.795 deg, position 1 | 7.96 | mm | 0.159 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.4381 | mm | 0.106 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.4394 | mm | 0.158 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
