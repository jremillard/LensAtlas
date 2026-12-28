# Camera lens, 8 elements, 49.98 mm, f/1.44

- lens: US8094385B2/embodiment-1
- source: US8094385B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.98
- f_number: 1.44
- half_field_deg: 23.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Image pickup lens and image pickup apparatus". It
has 8 elements and one aspheric surface. The focal length is 49.98 mm at f/1.44, with a half field
of 23.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.73 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.569 | 2 | 1.64769 / 33.84 | element 1 |
| 2 | 50.393 | 7.692 | air |  |
| 3 | 63.75 | 10.162 | 1.8042 / 46.5 | element 2 |
| 4 | -100.274 | 11.243 | air |  |
| 5 | 49.146 | 4.224 | 1.90366 / 31.32 | element 3 |
| 6 | 108.076 | 0.2 | air |  |
| 7 | 32.136 | 4.834 | 1.7725 / 49.62 | element 4 |
| 8 | 55.051 | 3.03 | air |  |
| 9 | 76.559 | 1.9 | 1.6727 / 32.17 | element 5 |
| 10 | 21.711 | 7.5 | air |  |
| 11 | infinity | 5.86 | air | stop |
| 12 | -23.151 | 1.8 | 1.72825 / 28.32 | element 6 |
| 13 | 46.466 | 8 | 1.72916 / 54.67 | element 7 |
| 14 | -37.27 | 1.007 | air |  |
| 15 | 177.747 | 5 | 1.8061 / 40.88 | element 8 |
| 16 | -45.545 | 32.6 | air | asphere |
| 17 | infinity | 2 | 1.5168 / 64.2 |  |
| 18 | infinity | 3.037115 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 2.62946E-06 | -3.74929E-09 | 1.6403E-11 | -2.65065E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.98 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
