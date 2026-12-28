# Camera lens, 13 elements, 21.78 mm, f/2.8

- lens: US9429741B2/embodiment-1
- source: US9429741B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.78
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image projection apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 21.78 mm at
f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.62 | 2.5 | 1.805 / 25.4 | element 1 |
| 2 | 25.53 | 7.59 | air |  |
| 3 | 75.8 | 3 | 1.531 / 55.9 | element 2, asphere |
| 4 | 31.32 | 16.3 | air | asphere |
| 5 | -30.46 | 2 | 1.487 / 70.2 | element 3 |
| 6 | 67.66 | 5.01 | air |  |
| 7 | 264.92 | 4.55 | 1.806 / 33.3 | element 4 |
| 8 | -56.77 | 35.45 | air |  |
| 9 | infinity | 5.03 | air |  |
| 10 | 47.3 | 2.35 | 1.487 / 70.2 | element 5 |
| 11 | 55.12 | 15.57 | air |  |
| 12 | 50.39 | 4.2 | 1.834 / 37.2 | element 6 |
| 13 | -5389.26 | 6.28 | air |  |
| 14 | infinity | 19.39 | air | stop |
| 15 | -150.01 | 1.3 | 1.806 / 33.3 | element 7 |
| 16 | 18.79 | 8.4 | 1.618 / 63.3 | element 8 |
| 17 | -30.81 | 1.21 | air |  |
| 18 | -20.49 | 1.3 | 1.805 / 25.4 | element 9 |
| 19 | -570.14 | 0.52 | air |  |
| 20 | 120.54 | 7.6 | 1.497 / 81.5 | element 10 |
| 21 | -23.89 | 1.57 | air |  |
| 22 | -95.95 | 1.85 | 1.8 / 29.8 | element 11 |
| 23 | 30.03 | 9.25 | 1.805 / 25.4 | element 12 |
| 24 | -67.24 | 1 | air |  |
| 25 | 62.41 | 3.7 | 1.805 / 25.4 | element 13 |
| 26 | 281.63 | 2.3 | air |  |
| 27 | infinity | 30 | 1.516 / 64.1 |  |
| 28 | infinity | 1.9 | air |  |
| 29 | infinity | 17.7 | 1.805 / 25.4 |  |
| 30 | infinity | 5 | air |  |
| 31 | infinity | 2.3 | 1.516 / 64.1 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.73E-05 | -3.17E-08 | 2.98E-11 | 1.09E-13 | -1.13E-16 | -3.59E-19 | 6.86E-22 |
| 4 | 0 | 1.22E-05 | -3.39E-08 | -1.53E-11 | 1.03E-13 | 1.31E-15 | -5.79E-18 | 7.26E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.78 | mm | 0.0871 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 59.2 | mm | 0.237 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms, stop.
