# Camera lens, 10 elements, 34.49 mm, f/2.05

- lens: US9625688B2/embodiment-1
- source: US9625688B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.49
- f_number: 2.05
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 10 elements and one aspheric surface. The focal length is 34.49 mm at
f/2.05, with a half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.841 | 2 | 1.48749 / 70.2 | element 1 |
| 2 | 36.325 | 3.37 | air |  |
| 3 | 60.9 | 4.53 | 1.7725 / 49.6 | element 2 |
| 4 | 253.393 | 9.91 | air |  |
| 5 | 478.362 | 1.5 | 1.58144 / 40.8 | element 3 |
| 6 | 19.063 | 9.05 | air |  |
| 7 | 32.422 | 4.55 | 1.883 / 40.8 | element 4 |
| 8 | -98.623 | 3.98 | air |  |
| 9 | -54.46 | 3.64 | 1.883 / 40.8 | element 5 |
| 10 | -20.463 | 1 | 1.61293 / 37 | element 6 |
| 11 | 63.422 | 3.24 | air |  |
| 12 | infinity | 2.68 | air | stop |
| 13 | 69.18 | 2.29 | 1.6968 / 55.5 | element 7 |
| 14 | -128.073 | 5.46 | air |  |
| 15 | -15.746 | 0.95 | 1.738 / 32.3 | element 8 |
| 16 | -131.434 | 4.37 | 1.59522 / 67.7 | element 9 |
| 17 | -18.862 | 0.2 | air |  |
| 18 | -91.82 | 3.48 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -23.365 | 38.300742 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | -1.49529E-05 | 4.91763E-09 | -4.11063E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.49 | mm | 0.138 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.3 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.1 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
