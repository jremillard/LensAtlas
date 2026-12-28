# Camera lens, 15 elements, 82.88 mm, f/1.45

- lens: US10754169B2/embodiment-8
- source: US10754169B2
- example: Embodiment 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.88
- f_number: 1.45
- half_field_deg: 14.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 15 elements and one aspheric surface. The focal length is 82.88 mm at
f/1.45, with a half field of 14.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.63 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.265 | 7.42 | 1.5927 / 35.3 | element 1 |
| 2 | 653.117 | 0.15 | air |  |
| 3 | 51.322 | 6.97 | 1.72916 / 54.7 | element 2 |
| 4 | 110.069 | 3.93 | air |  |
| 5 | 145.278 | 1.8 | 1.65412 / 39.7 | element 3 |
| 6 | 35.535 | 5.09 | air |  |
| 7 | 78.889 | 7.48 | 1.59522 / 67.7 | element 4 |
| 8 | -122.377 | 1.2 | 1.65412 / 39.7 | element 5 |
| 9 | 163.38 | 18.44 | air |  |
| 10 | 133.86 | 1.2 | 1.69895 / 30.1 | element 6 |
| 11 | 29.462 | 8.54 | 1.8515 / 40.8 | element 7 |
| 12 | 376.721 | 2.49 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 242.353 | 1 | 1.72825 / 28.5 | element 8 |
| 15 | 36.565 | 6.41 | air |  |
| 16 | -57.835 | 1 | 1.59551 / 39.2 | element 9 |
| 17 | 42.485 | 5.49 | 1.92286 / 20.9 | element 10 |
| 18 | -947.299 | 2 | air |  |
| 19 | 64.985 | 7.9 | 1.804 / 46.6 | element 11 |
| 20 | -45.493 | 1.2 | 1.85478 / 24.8 | element 12 |
| 21 | 133.263 | 1.73 | air |  |
| 22 | 440.703 | 6.19 | 1.91082 / 35.3 | element 13 |
| 23 | -42.161 | 1.4 | 1.5927 / 35.3 | element 14 |
| 24 | 39.851 | 7.24 | 1.8322 / 40.1 | element 15 |
| 25 | -350.28 | -0.05 | air | asphere |
| 26 | infinity | 38.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 171.721 | 3.2727E-06 | -2.07042E-10 | 4.15642E-12 | -3.82721E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.88 | mm | 0.332 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.18 | mm | 0.153 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.63 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
