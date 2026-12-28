# Wide-angle lens, 8 elements, 4.856 mm, f/1.63

- lens: US12392992B2/embodiment-2
- source: US12392992B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.856
- f_number: 1.63
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Imaging
optical system and camera". It has 8 elements and 4 aspheric surfaces. The focal length is 4.856 mm
at f/1.63, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8672 | 1.47 | 1.8061 / 40.7 | element 1, asphere |
| 2 | 2.8763 | 2.9491 | air | asphere |
| 3 | -5.3975 | 4.0381 | 1.8061 / 40.7 | element 2, asphere |
| 4 | -6.9947 | -0.0528 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | 16.8571 | 4.4811 | 1.59282 / 68.6 | element 3 |
| 7 | -7.4748 | 1.2091 | air |  |
| 8 | 17.6446 | 4.0878 | 1.59282 / 68.6 | element 4 |
| 9 | -5.7392 | 0.005 | 1.56732 / 42.8 | element 5 |
| 10 | -5.7392 | 0.6 | 1.92286 / 20.9 | element 6 |
| 11 | -19.4034 | 0.005 | 1.56732 / 42.8 | element 7 |
| 12 | -19.4034 | 1.4464 | 1.72916 / 54.7 | element 8 |
| 13 | -12.5368 | 5.255584 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.24254 | -3.72448E-03 | 3.6441E-07 | 4.29785E-06 | -1.4395E-07 |
| 2 | -3.10503 | 7.07333E-03 | -1.05225E-03 | 1.03201E-04 | -3.17322E-06 |
| 3 | 1.05412 | -8.04282E-04 | 6.37489E-05 | 5.83983E-06 | -5.99813E-08 |
| 4 | 0 | 2.22241E-04 | 2.22692E-05 | 2.0764E-07 | 8.2234E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.856 | mm | 0.0194 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.2555 | mm | 0.021 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 4.0341 | mm | 0.0807 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- The patent says its 'angle of view' and ω are the horizontal half angle of view, so the half field
  and image height are horizontal values, not diagonal.
