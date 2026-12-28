# Camera lens, 5 elements, 6.3 mm, f/2.88

- lens: US7110188B2/embodiment-5
- source: US7110188B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.88
- half_field_deg: 30.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Small imaging lens and imaging
apparatus". It has 5 elements and 6 aspheric surfaces. The focal length is 6.3 mm at f/2.88, with a
half field of 30.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.589 | 1 | 1.525 / 56 | element 1, asphere |
| 2 | -3.717 | 0.2 | air | asphere |
| 3 | infinity | 0.3 | air | stop in the patent, stop |
| 4 | 3.807 | 2.82 | 1.7725 / 49.6 | 3 in the patent, element 2 |
| 5 | -3.247 | 0.5 | 1.80518 / 25.4 | 4 in the patent, element 3 |
| 6 | -108.582 | 1.78 | air | 5 in the patent |
| 7 | -1.383 | 0.8 | 1.525 / 56 | 6 in the patent, element 4, asphere |
| 8 | -1.527 | 0.28 | air | 7 in the patent, asphere |
| 9 | -17.905 | 1.14 | 1.525 / 56 | 8 in the patent, element 5, asphere |
| 10 | -191.94 | 0.5 | air | 9 in the patent, asphere |
| 11 | infinity | 0.4 | 1.51633 / 64.1 | 10 in the patent |
| 12 | infinity | 0.2 | air | 11 in the patent |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | 12 in the patent |
| 14 | infinity | 0.535706 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.78123 | 1.53449E-03 | 1.02054E-04 | -1.22333E-06 | 0 | 0 |
| 2 | 0.015488 | 8.41192E-03 | -5.80279E-05 | 2.79449E-05 | 0 | 0 |
| 7 | -1.44086 | -5.28384E-02 | 9.44615E-03 | 1.93019E-03 | -4.16332E-04 | 0 |
| 8 | -0.916098 | -9.38012E-04 | 2.19031E-03 | 1.06223E-03 | -8.94564E-05 | 0 |
| 9 | 0.381666 | -3.43659E-03 | -6.72019E-05 | -5.99934E-05 | -7.68731E-06 | 2.1546E-06 |
| 10 | 0.01 | -1.24178E-02 | 7.5502E-04 | -8.1415E-05 | 1.8005E-06 | 8.6085E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
