# Camera lens, 10 elements, 34.5 mm, f/2.05

- lens: US9625688B2/embodiment-3
- source: US9625688B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.5
- f_number: 2.05
- half_field_deg: 32.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 10 elements and one aspheric surface. The focal length is 34.5 mm at
f/2.05, with a half field of 32.09 degrees.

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
- Half field: 32.09 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.195 | 2 | 1.48749 / 70.2 | element 1 |
| 2 | 36.05 | 3.76 | air |  |
| 3 | 63.886 | 4.12 | 1.7725 / 49.6 | element 2 |
| 4 | 221.701 | 11.17 | air |  |
| 5 | -214.904 | 1.5 | 1.58144 / 40.8 | element 3 |
| 6 | 19.706 | 8.54 | air |  |
| 7 | 37.566 | 4.39 | 1.883 / 40.8 | element 4 |
| 8 | -77.437 | 4.2 | air |  |
| 9 | -49.84 | 3.75 | 1.883 / 40.8 | element 5 |
| 10 | -19.588 | 1 | 1.60342 / 38 | element 6 |
| 11 | 202.255 | 2.4 | air |  |
| 12 | infinity | 2.64 | air | stop |
| 13 | 98.946 | 1.79 | 1.72916 / 54.7 | element 7 |
| 14 | -203.419 | 5.7 | air |  |
| 15 | -15.432 | 0.95 | 1.68893 / 31.1 | element 8 |
| 16 | -78.954 | 4.52 | 1.497 / 81.5 | element 9 |
| 17 | -17.33 | 0.2 | air |  |
| 18 | -104.072 | 3.57 | 1.58313 / 59.4 | element 10, asphere |
| 19 | -23.339 | 38.29815 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | -1.57839E-05 | 8.94837E-09 | -5.94828E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.5 | mm | 0.138 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.3 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.09 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
