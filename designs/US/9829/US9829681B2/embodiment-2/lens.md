# Camera lens, 13 elements, 46.39 mm, f/3.5

- lens: US9829681B2/embodiment-2
- source: US9829681B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.39
- f_number: 3.5
- half_field_deg: 16.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 13 elements and one aspheric surface. The focal length is 46.39 mm at
f/3.5, with a half field of 16.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.507 | 2.92 | 1.6968 / 55.5 | element 1 |
| 2 | -75.65 | 0.15 | air |  |
| 3 | 21.575 | 3.84 | 1.6968 / 55.5 | element 2 |
| 4 | -35.587 | 1.3 | 1.84666 / 23.8 | element 3 |
| 5 | 70.999 | 0.93 | air |  |
| 6 | 96.332 | 1 | 1.91082 / 35.3 | element 4 |
| 7 | 14.817 | 2.09 | air |  |
| 8 | -16.805 | 1.1 | 1.8061 / 40.9 | element 5 |
| 9 | 17.099 | 2.51 | 1.84666 / 23.8 | element 6 |
| 10 | -31.752 | 8.47 | air |  |
| 11 | infinity | 1.38 | air | stop |
| 12 | -90.127 | 1.81 | 1.6968 / 55.5 | element 7 |
| 13 | -23.402 | 0.2 | air |  |
| 14 | 33.635 | 2.89 | 1.6968 / 55.5 | element 8 |
| 15 | -17.086 | 1.2 | 1.76192 / 26.5 | element 9 |
| 16 | -56.766 | 1.24 | air |  |
| 17 | -43.867 | 1.47 | 1.84666 / 23.8 | element 10 |
| 18 | -21.654 | 1 | 1.6968 / 55.5 | element 11 |
| 19 | 46.687 | 13.43 | air |  |
| 20 | 39.884 | 5.75 | 1.58313 / 59.4 | element 12, asphere |
| 21 | -23.659 | 3.35 | air |  |
| 22 | -14.126 | 1.24 | 1.84666 / 23.8 | element 13 |
| 23 | -42.348 | 16.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 2.69015E-05 | 1.37498E-07 | -7.75918E-10 | 6.57048E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.39 | mm | 0.186 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.08 | mm | 0.0643 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.41 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
