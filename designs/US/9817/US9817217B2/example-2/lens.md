# Camera lens, 5 elements, 5.52 mm, f/1.59

- lens: US9817217B2/example-2
- source: US9817217B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 1.59
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, camera device, and
portable information terminal apparatus". It has 5 elements and one aspheric surface. The focal
length is 5.52 mm at f/1.59, with a half field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.642 | 0.8 | 1.51633 / 64.14 | element 1 |
| 2 | 4.197 | 0.29 | air |  |
| 3 | 5.97 | 1.49 | 1.92286 / 18.9 | element 2 |
| 4 | 22.816 | 0.17 | air |  |
| 5 | infinity | 1.18 | air | stop |
| 6 | -4.278 | 1.71 | 1.89286 / 20.36 | element 3 |
| 7 | 17.795 | 2.3 | 1.804 / 46.58 | element 4 |
| 8 | -5.697 | 0.15 | air |  |
| 9 | 7.285 | 2.95 | 1.61881 / 63.85 | element 5, asphere |
| 10 | -12.62 | 1 | air |  |
| 11 | infinity | 0.3 | 1.54437 / 70.71 |  |
| 12 | infinity | 5.25 | air |  |
| 13 | infinity | 0.4 | 1.5068 / 46.07 |  |
| 14 | infinity | 1.002014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.06384 | -6.02437E-04 | -2.72886E-06 | -1.94106E-08 | -1.02174E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
