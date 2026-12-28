# Camera lens, 9 elements, 21.6 mm, f/3.3

- lens: US7411746B2/table-7
- source: US7411746B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.6
- f_number: 3.3
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Wide-angle lens system". It has 9 elements and
one aspheric surface. The focal length is 21.6 mm at f/3.3, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.147 | 2.8 | 1.6968 / 55.5 | element 1 |
| 2 | 103.268 | 0.1 | air |  |
| 3 | 21.829 | 1.1 | 1.83399 / 42.3 | element 2 |
| 4 | 8.521 | 7.22 | air |  |
| 5 | 36.638 | 1.14 | 1.77617 / 48.6 | element 3 |
| 6 | 8.104 | 6 | 1.70992 / 29 | element 4 |
| 7 | 2239.858 | 2.09 | air |  |
| 8 | infinity | 2.08 | air | stop in the patent, stop |
| 9 | -19.436 | 2.7 | 1.72916 / 54.7 | 8 in the patent, element 5 |
| 10 | -8.327 | 1 | 1.72822 / 27.4 | 9 in the patent, element 6 |
| 11 | infinity | 2.3 | 1.69513 / 54.4 | 10 in the patent, element 7 |
| 12 | -21.099 | 0.1 | air | 11 in the patent |
| 13 | -66.857 | 0.1 | 1.52972 / 42.7 | 12 in the patent, element 8, asphere |
| 14 | -57.062 | 2.59 | 1.7725 / 49.6 | 13 in the patent, element 9 |
| 15 | -15.214 | 36.699072 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0 | -4.195E-05 | -1.0897E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.6 | mm | 0.0864 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.7 | mm | 0.147 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
