# Camera lens, 11 elements, 24.7 mm, f/1.44

- lens: US8000035B2/table-1
- source: US8000035B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.7
- f_number: 1.44
- half_field_deg: 41.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, optical apparatus, and method
for focusing". It has 11 elements and 2 aspheric surfaces. The focal length is 24.7 mm at f/1.44,
with a half field of 41.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.18 | 2.6 | 1.804 / 46.57 | element 1 |
| 2 | 27 | 6.23 | air |  |
| 3 | 45 | 2.3 | 1.772499 / 49.6 | element 2 |
| 4 | 28.8 | 6.75 | air | asphere |
| 5 | 97.97 | 1.6 | 1.496999 / 81.54 | element 3 |
| 6 | 47.69 | 7.4 | air |  |
| 7 | 62.34 | 6.1 | 1.90366 / 31.31 | element 4 |
| 8 | -167.37 | 9 | air |  |
| 9 | -101.31 | 1.2 | 1.804 / 46.57 | element 5 |
| 10 | 83.83 | 0.56 | air |  |
| 11 | 37.28 | 7.84 | 1.816 / 46.62 | element 6 |
| 12 | -44.22 | 1.2 | 1.784723 / 25.68 | element 7 |
| 13 | -97.41 | 9.4 | air |  |
| 14 | infinity | 7.3 | air | stop |
| 15 | -20.21 | 1.2 | 1.805181 / 25.46 | element 8 |
| 16 | 58.98 | 8 | 1.816 / 46.62 | element 9 |
| 17 | -52.18 | 1.91 | air | asphere |
| 18 | 676.8 | 6.57 | 1.729157 / 54.68 | element 10 |
| 19 | -32.13 | 0.2 | air |  |
| 20 | -56.11 | 4.21 | 1.729157 / 54.68 | element 11 |
| 21 | -32.58 | 38.104323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 1.494E-06 | -4.0717E-09 | 1.2349E-11 | -2.3711E-14 | 1.0852E-17 |
| 17 | 0.0192 | 1.5774E-05 | 1.574E-08 | -3.0658E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7 | mm | 0.0988 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.1 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.17 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1499): the printed height is that without distortion.
