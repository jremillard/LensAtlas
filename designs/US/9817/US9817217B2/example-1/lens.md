# Camera lens, 5 elements, 5.53 mm, f/1.57

- lens: US9817217B2/example-1
- source: US9817217B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 1.57
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, camera device, and
portable information terminal apparatus". It has 5 elements and one aspheric surface. The focal
length is 5.53 mm at f/1.57, with a half field of 34.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20 | 0.8 | 1.51633 / 64.14 | element 1 |
| 2 | 4.826 | 1.02 | air |  |
| 3 | 7.234 | 1.51 | 1.92286 / 18.9 | element 2 |
| 4 | 30 | 0.97 | air |  |
| 5 | infinity | 0.93 | air | stop |
| 6 | -5.21 | 1.8 | 1.84666 / 23.78 | element 3 |
| 7 | 7.902 | 2.58 | 1.717 / 47.93 | element 4 |
| 8 | -6.369 | 0.15 | air |  |
| 9 | 7.776 | 2.67 | 1.61881 / 63.85 | element 5, asphere |
| 10 | -12.064 | 1 | air |  |
| 11 | infinity | 0.3 | 1.54437 / 70.71 |  |
| 12 | infinity | 6.35 | air |  |
| 13 | infinity | 0.4 | 1.5068 / 46.07 |  |
| 14 | infinity | 1.003022 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.10208 | -5.16075E-04 | -1.69452E-06 | 3.12012E-08 | -1.87456E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
