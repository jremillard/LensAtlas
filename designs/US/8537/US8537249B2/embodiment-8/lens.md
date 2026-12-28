# Camera lens, 13 elements, 15.45 mm, f/3.61

- lens: US8537249B2/embodiment-8
- source: US8537249B2
- example: Embodiment 8, TABLE-US-00029 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.45
- f_number: 3.61
- half_field_deg: 38.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 13 elements and 5 aspheric surfaces. The focal length is 15.45
mm at f/3.61, with a half field of 38.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1157 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.4275 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 19.9036 | 5.4595 | 1.772 / 50 | element 2 |
| 3 | 789.187 | 1.1121 | air | asphere |
| 4 | -1212.7336 | 0.85 | 1.91082 / 35.2 | element 3 |
| 5 | 9.995 | 3.7197 | air |  |
| 6 | -24.5849 | 1 | 1.694 / 56.3 | element 4, asphere |
| 7 | 36.1331 | 0.15 | air |  |
| 8 | 21.1377 | 1.9397 | 1.94595 / 18 | element 5 |
| 9 | 155.3315 | 14.8073 | air |  |
| 10 | 10.007 | 2.1554 | 1.70154 / 41.1 | element 6 |
| 11 | 17.0094 | 0.15 | air |  |
| 12 | 9.5917 | 0.5 | 1.90366 / 31.3 | element 7 |
| 13 | 6.2116 | 2.5722 | 1.512 / 52.1 | element 8 |
| 14 | 13.3104 | 2.2798 | air | asphere |
| 15 | infinity | 3.5 | air | stop |
| 16 | 16.6001 | 3.1714 | 1.5425 / 62.9 | element 9, asphere |
| 17 | -10.9398 | 0.5 | 1.78472 / 25.7 | element 10 |
| 18 | -16.7914 | 3.1 | air |  |
| 19 | 19.9995 | 0.6 | 1.8061 / 33.3 | element 11 |
| 20 | 11.346 | 4.6826 | air |  |
| 21 | -17.8052 | 0.6 | 1.8061 / 33.3 | element 12 |
| 22 | -37.2607 | 2.3035 | air |  |
| 23 | 95.8808 | 3.8966 | 1.81 / 41 | element 13 |
| 24 | -38.5483 | 14.949486 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.69002E-06 | 0 |
| 6 | 0 | 1.32707E-05 | 1.78869E-07 |
| 14 | 0 | 1.86448E-04 | 1.70072E-06 |
| 16 | 0 | -8.76199E-05 | 3.00389E-07 |
| 24 | 0 | 2.15266E-06 | -1.17156E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.4499 | mm | 0.0618 | printed | TABLE-US-00029 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.95 | mm | 0.0598 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.1157 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
