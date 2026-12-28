# Camera lens, 12 elements, 34.2 mm, f/1.45

- lens: US10551599B2/embodiment-4
- source: US10551599B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.2
- f_number: 1.45
- half_field_deg: 32.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Soft focus optical system, soft focus
adapter, soft focus lens, and image pickup apparatus". It has 12 elements and one aspheric surface.
The focal length is 34.2 mm at f/1.45, with a half field of 32.32 degrees.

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
- Half field: 32.32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 320.116 | 2.8 | 1.51633 / 64.1 | element 1 |
| 2 | 41.977 | 5.78 | air |  |
| 3 | 174.176 | 2.3 | 1.51823 / 58.9 | element 2 |
| 4 | 39.095 | 14.53 | air |  |
| 5 | 83.274 | 4.44 | 1.7725 / 49.6 | element 3 |
| 6 | -395.333 | 6.26 | air |  |
| 7 | 57.067 | 5.14 | 1.7725 / 49.6 | element 4 |
| 8 | -200.681 | 8.71 | air |  |
| 9 | 607.365 | 6.47 | 1.7725 / 49.6 | element 5 |
| 10 | -28.883 | 1.5 | 1.65412 / 39.7 | element 6 |
| 11 | 57.419 | 4.23 | air |  |
| 12 | infinity | 7.82 | air | stop |
| 13 | -19.812 | 1.6 | 1.80518 / 25.4 | element 7 |
| 14 | 162.417 | 4.9 | 1.83481 / 42.7 | element 8 |
| 15 | -75.797 | 0.2 | air | asphere |
| 16 | -470.465 | 6.6 | 1.7725 / 49.6 | element 9 |
| 17 | -32.806 | 0.2 | air |  |
| 18 | -154.187 | 6.32 | 1.7725 / 49.6 | element 10 |
| 19 | -34.95 | 1 | air |  |
| 20 | 69.471 | 1.99 | 1.43875 / 94.7 | element 11 |
| 21 | 58.444 | 1.88 | air |  |
| 22 | 101.252 | 1.99 | 1.51633 / 64.1 | element 12 |
| 23 | 118.838 | 33.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 4.82454 | 1.27386E-05 | 2.4658E-09 | -1.63965E-11 | 1.16481E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.2 | mm | 0.137 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 33.32 | mm | 0.133 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.32 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.141): the printed height is that without distortion.
