# Camera lens, 5 elements, 5.55 mm, f/2.88

- lens: US7432974B2/table-1
- source: US7432974B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 2.88
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Image pickup device and image pickup optical
system". It has 5 elements and one aspheric surface. The focal length is 5.55 mm at f/2.88, with a
half field of 32.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.9598 | 2.42 | 1.84666 / 23.78 | element 1 |
| 2 | 56.3701 | 0.27 | air |  |
| 3 | 7.6185 | 0.87 | 1.48749 / 70.21 | element 2 |
| 4 | 2.4917 | 3.3154 | air |  |
| 5 | infinity | 1.0735 | air | stop |
| 6 | -8.2879 | 0.8 | 1.84666 / 23.78 | element 3 |
| 7 | 10.5 | 3.79 | 1.72916 / 54.68 | element 4 |
| 8 | -5.2842 | 0.15 | air |  |
| 9 | 9.8776 | 3.37 | 1.56384 / 60.67 | element 5, asphere |
| 10 | -13.3796 | 2.71 | air |  |
| 11 | infinity | 2.32 | 1.51633 / 64.14 |  |
| 12 | infinity | 1.6 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.0048 | air |  |
| 15 | infinity | 0.000238 | 1.89419 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | -3.693E-04 | 7.0898E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.2 deg | 3.32 | mm | 0.0664 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful value** `ih` (calculated 3.3899): the printed height may be that of the image sensor,
  or a rounded field angle.
