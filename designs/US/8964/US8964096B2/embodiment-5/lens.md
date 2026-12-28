# Camera lens, 8 elements, 48.6 mm, f/1.44

- lens: US8964096B2/embodiment-5
- source: US8964096B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.6
- f_number: 1.44
- half_field_deg: 24.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It has 8
elements and one aspheric surface. The focal length is 48.6 mm at f/1.44, with a half field of 24.34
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
- Half field: 24.34 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.255 | 6.852 | 1.7725 / 49.6 | element 1 |
| 2 | 1172.735 | 0.2 | air |  |
| 3 | 31.831 | 5 | 1.910822 / 35.2 | element 2 |
| 4 | 42.789 | 2.348 | air |  |
| 5 | 82.956 | 1.3 | 1.62004 / 36.3 | element 3 |
| 6 | 21.75 | 14.256 | air |  |
| 7 | infinity | 7 | air | stop |
| 8 | -22.334 | 3.213 | 1.761818 / 26.6 | element 4 |
| 9 | 500 | 5.816 | 1.834805 / 42.7 | element 5 |
| 10 | -35.431 | 0.1 | air |  |
| 11 | 45.958 | 7.831 | 1.834805 / 42.7 | element 6 |
| 12 | -48.332 | 1.924 | 1.62588 / 35.7 | element 7 |
| 13 | 34.937 | 2.179 | air |  |
| 14 | 80.52 | 5.428 | 1.8042 / 46.5 | element 8 |
| 15 | -58.021 | 37.023877 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 3.06E-06 | -2.98E-10 | 3.34E-12 | 3.01E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.6 | mm | 0.194 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37 | mm | 0.148 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
