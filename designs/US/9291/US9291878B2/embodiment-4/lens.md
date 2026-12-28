# Camera lens, 14 elements, 41.65 mm, f/1.25

- lens: US9291878B2/embodiment-4
- source: US9291878B2
- example: Embodiment 4, TABLE-US-00022 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.65
- f_number: 1.25
- half_field_deg: 14.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus and camera system". It has 14 elements and 2
aspheric surfaces. The focal length is 41.65 mm at f/1.25, with a half field of 14.63 degrees.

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
- Half field: 14.6346 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.9042 | 4.4261 | 2.00069 / 25.5 | element 1 |
| 2 | -674.8712 | 0.4 | air |  |
| 3 | 21.2272 | 4.3005 | 1.618 / 63.4 | element 2 |
| 4 | 25.9779 | 3.285 | air |  |
| 5 | 77.8791 | 1 | 1.76182 / 26.6 | element 3 |
| 6 | 19.5148 | 6.9661 | air |  |
| 7 | infinity | 4.954 | air | stop |
| 8 | -21.7497 | 1 | 1.74077 / 27.8 | element 4 |
| 9 | -2150.8365 | 5.0609 | 1.59282 / 68.6 | element 5 |
| 10 | -32.1527 | 0.2 | air |  |
| 11 | -49.4386 | 1 | 1.72825 / 28.3 | element 6 |
| 12 | 78.7359 | 6.9505 | 1.91082 / 35.2 | element 7 |
| 13 | -38.2384 | 0.2 | air |  |
| 14 | 39.8255 | 5.5022 | 1.7725 / 49.5 | element 8, asphere |
| 15 | -307.8119 | 1.8 | air |  |
| 16 | 1522.9839 | 0.8 | 1.51823 / 59 | element 9 |
| 17 | 24.441 | 7.1812 | air |  |
| 18 | 22.0469 | 2.4988 | 1.497 / 81.6 | element 10 |
| 19 | 26.4049 | 3.9137 | air |  |
| 20 | 29.4591 | 4.061 | 1.58913 / 61.3 | element 11, asphere |
| 21 | -1173.8637 | 0.8 | air |  |
| 22 | 55.7141 | 1.1937 | 1.65412 / 39.7 | element 12 |
| 23 | 20.4717 | 3.0252 | air |  |
| 24 | 42.2233 | 5.8869 | 1.881 / 40.1 | element 13 |
| 25 | -27.3759 | 1 | 1.72047 / 34.7 | element 14 |
| 26 | 165.7119 | 14.8942 | air |  |
| 27 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -9.05394E-07 | -5.35979E-09 | 2.80118E-11 | -1.50063E-14 | -1.18866E-15 | 1.02279E-17 | -4.14772E-20 |
| 20 | 0 | -5.09864E-06 | 1.17106E-07 | -3.23255E-09 | 4.57528E-11 | -3.41477E-13 | 9.69667E-16 | 3.21495E-18 |

| surface | A18 | A20 |
|---|---|---|
| 14 | 8.42737E-23 | -6.79062E-26 |
| 20 | -2.94143E-20 | 5.80037E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.6496 | mm | 0.167 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.6346 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
