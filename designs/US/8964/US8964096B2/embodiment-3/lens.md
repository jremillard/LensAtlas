# Camera lens, 8 elements, 50.3 mm, f/1.44

- lens: US8964096B2/embodiment-3
- source: US8964096B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.3
- f_number: 1.44
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It has 8
elements and one aspheric surface. The focal length is 50.3 mm at f/1.44, with a half field of 23.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.064 | 6.968 | 1.7725 / 49.6 | element 1 |
| 2 | 514.332 | 0.2 | air |  |
| 3 | 32.939 | 4.6 | 1.910822 / 35.2 | element 2 |
| 4 | 45 | 2.869 | air |  |
| 5 | 85.312 | 1.3 | 1.62004 / 36.3 | element 3 |
| 6 | 21.512 | 10.869 | air |  |
| 7 | infinity | 9 | air | stop |
| 8 | -23.473 | 3.213 | 1.805181 / 25.4 | element 4 |
| 9 | 100 | 6.804 | 1.83045 / 43.2 | element 5 |
| 10 | -38.225 | 0.1 | air |  |
| 11 | 59.513 | 7.297 | 1.861181 / 39.6 | element 6 |
| 12 | -45 | 1.924 | 1.60342 / 38 | element 7 |
| 13 | 40.73 | 1.856 | air |  |
| 14 | 75.725 | 6 | 1.8042 / 46.5 | element 8 |
| 15 | -62.169 | 37.036964 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 2.59E-06 | 3.19E-10 | -1.39E-12 | 5.18E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.3 | mm | 0.201 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37 | mm | 0.148 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
