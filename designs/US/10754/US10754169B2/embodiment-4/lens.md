# Camera lens, 15 elements, 84 mm, f/1.45

- lens: US10754169B2/embodiment-4
- source: US10754169B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84
- f_number: 1.45
- half_field_deg: 14.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 15 elements and one aspheric surface. The focal length is 84 mm at
f/1.45, with a half field of 14.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.898 | 5.5 | 2.001 / 29.1 | element 1 |
| 2 | 121.347 | 0.15 | air |  |
| 3 | 60.105 | 9.32 | 1.43875 / 94.9 | element 2 |
| 4 | 444.575 | 0.15 | air |  |
| 5 | 54.868 | 4.17 | 1.76385 / 48.5 | element 3 |
| 6 | 78.619 | 2.65 | air |  |
| 7 | 230.427 | 1.8 | 1.738 / 32.3 | element 4 |
| 8 | 34.71 | 18.99 | air |  |
| 9 | 67.494 | 1.2 | 1.76182 / 26.5 | element 5 |
| 10 | 27.221 | 9.15 | 1.8515 / 40.8 | element 6 |
| 11 | 273.577 | 2.5 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 251.3 | 1 | 1.76182 / 26.5 | element 7 |
| 14 | 39.817 | 5.93 | air |  |
| 15 | -58.186 | 1 | 1.65412 / 39.7 | element 8 |
| 16 | 46.779 | 5.2 | 1.92286 / 20.9 | element 9 |
| 17 | -357.384 | 1.24 | air |  |
| 18 | 99.843 | 8.01 | 1.497 / 81.5 | element 10 |
| 19 | -33.678 | 1.2 | 1.69895 / 30.1 | element 11 |
| 20 | 45.038 | 4.34 | 1.91082 / 35.3 | element 12 |
| 21 | 186.083 | 0.73 | air |  |
| 22 | 138.779 | 7.29 | 2.001 / 29.1 | element 13 |
| 23 | -39.345 | 1.4 | 1.68893 / 31.1 | element 14 |
| 24 | 33.729 | 8.54 | 1.8322 / 40.1 | element 15 |
| 25 | -224.48 | 37.99 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 35.2232 | 3.1456E-06 | 1.32292E-09 | -1.17149E-12 | 1.73525E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84 | mm | 0.336 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.99 | mm | 0.152 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.44 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
