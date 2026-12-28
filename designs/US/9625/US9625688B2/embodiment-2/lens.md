# Camera lens, 10 elements, 34.49 mm, f/2.02

- lens: US9625688B2/embodiment-2
- source: US9625688B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.49
- f_number: 2.02
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 10 elements and one aspheric surface. The focal length is 34.49 mm at
f/2.02, with a half field of 32.1 degrees.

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
| 1 | 132.46 | 2 | 1.62299 / 58.2 | element 1 |
| 2 | 34.266 | 4.76 | air |  |
| 3 | 93.71 | 4.21 | 1.7725 / 49.6 | element 2 |
| 4 | -524.055 | 9.95 | air |  |
| 5 | 68.381 | 1.5 | 1.60562 / 43.7 | element 3 |
| 6 | 22.966 | 7.04 | air |  |
| 7 | 27.744 | 6.32 | 1.83481 / 42.7 | element 4 |
| 8 | -106.109 | 2.76 | air |  |
| 9 | -52.472 | 3.53 | 1.834 / 37.2 | element 5 |
| 10 | -23.397 | 1.1 | 1.59551 / 39.2 | element 6 |
| 11 | 36.125 | 3.72 | air |  |
| 12 | infinity | 2.35 | air | stop |
| 13 | 72.096 | 2.3 | 1.72916 / 54.7 | element 7 |
| 14 | -124.797 | 5.65 | air |  |
| 15 | -14.42 | 1 | 1.78472 / 25.7 | element 8 |
| 16 | -102.223 | 3.96 | 1.83481 / 42.7 | element 9 |
| 17 | -20.023 | 0.2 | air |  |
| 18 | -58.818 | 4.29 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -20.458 | 37.591539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | -1.82729E-05 | 3.11467E-08 | -5.17296E-10 | 2.93372E-12 | -5.92984E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.49 | mm | 0.138 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.58 | mm | 0.15 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.1 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
