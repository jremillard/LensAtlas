# Camera lens, 10 elements, 34.47 mm, f/2.05

- lens: US9625688B2/embodiment-4
- source: US9625688B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.47
- f_number: 2.05
- half_field_deg: 32.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 10 elements and one aspheric surface. The focal length is 34.47 mm at
f/2.05, with a half field of 32.11 degrees.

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
- Half field: 32.11 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.683 | 2 | 1.48749 / 70.2 | element 1 |
| 2 | 39.154 | 3.56 | air |  |
| 3 | 75.419 | 4.65 | 1.7725 / 49.6 | element 2 |
| 4 | -24596.307 | 10.41 | air |  |
| 5 | -220.72 | 1.5 | 1.58144 / 40.8 | element 3 |
| 6 | 19.974 | 7.76 | air |  |
| 7 | 32.644 | 4.39 | 1.883 / 40.8 | element 4 |
| 8 | -112.408 | 4.77 | air |  |
| 9 | -61.668 | 3.78 | 1.883 / 40.8 | element 5 |
| 10 | -20.465 | 1 | 1.62004 / 36.3 | element 6 |
| 11 | 114.664 | 2.62 | air |  |
| 12 | infinity | 2.52 | air | stop |
| 13 | 74.645 | 2.15 | 1.72916 / 54.7 | element 7 |
| 14 | -129.232 | 5.32 | air |  |
| 15 | -16.296 | 0.95 | 1.738 / 32.3 | element 8 |
| 16 | -293.682 | 5.27 | 1.59522 / 67.7 | element 9 |
| 17 | -20.362 | 0.2 | air |  |
| 18 | -67.364 | 3.35 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -22.066 | 38.292492 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | -1.61559E-05 | 3.7481E-09 | -5.07547E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.47 | mm | 0.138 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.3 | mm | 0.153 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.11 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.2023): the printed height is that without distortion.
