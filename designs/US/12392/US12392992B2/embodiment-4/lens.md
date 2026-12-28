# Wide-angle lens, 8 elements, 5.319 mm, f/1.44

- lens: US12392992B2/embodiment-4
- source: US12392992B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.319
- f_number: 1.44
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Imaging
optical system and camera". It has 8 elements and 2 aspheric surfaces. The focal length is 5.319 mm
at f/1.44, with a half field of 62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8578 | 1.6966 | 1.81055 / 41.1 | element 1, asphere |
| 2 | 2.6862 | 3.1061 | air | asphere |
| 3 | -27.9306 | 0.6092 | 1.70154 / 41.2 | element 2 |
| 4 | 8.5098 | 1.1645 | air |  |
| 5 | 10.3243 | 4.1278 | 1.95375 / 32.3 | element 3 |
| 6 | -17.1578 | 2.3535 | air |  |
| 7 | infinity | 0.2371 | air | stop |
| 8 | 71.0055 | 4.4556 | 1.59282 / 68.6 | element 4 |
| 9 | -4.4585 | 0.005 | 1.56732 / 42.8 | element 5 |
| 10 | -4.4585 | 0.6585 | 1.92286 / 20.9 | element 6 |
| 11 | -8.9471 | 0.5317 | air |  |
| 12 | 9.8382 | 4.9991 | 1.8042 / 46.5 | element 7 |
| 13 | -17.3689 | 1.2438 | air |  |
| 14 | -10.6875 | 2.2095 | 1.80518 / 25.5 | element 8 |
| 15 | -69.2891 | 2.467733 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.460947 | -1.94353E-03 | -1.08387E-04 | 4.91796E-06 | -9.02563E-08 | 4.53987E-10 |
| 2 | -0.990859 | -1.56624E-03 | -2.34822E-04 | 1.77182E-05 | -3.45447E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.319 | mm | 0.0213 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.4677 | mm | 0.00987 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 62.0 deg | 4.0359 | mm | 0.0807 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- The patent says its 'angle of view' and ω are the horizontal half angle of view, so the half field
  and image height are horizontal values, not diagonal.
