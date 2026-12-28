# Zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92

- lens: US11079577B2/example-3
- source: US11079577B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 2.92
- half_field_deg: 45.13 to 17.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 15 elements and 4
aspheric surfaces. The focal length is 22.7 to 67.9 mm at f/2.92, with a half field of 45.13 to
17.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d17 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 2.92 | 45.13 | 59.091 | 13.328 | 2.5 | 9.032 | 12.353 | 2.147 | 16.687769 |
| 2 | 50 | 2.92 | 23.69 | 10.83 | 1 | 14.191 | 7.248 | 19.355 | 3.969 | 28.180537 |
| 3 | 67.9 | 2.92 | 17.64 | 2 | 1 | 22.877 | 2 | 19.924 | 2.006 | 36.331681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 29.9416 | 15.494 | air | asphere |
| 3 | -200.8674 | 2.1 | 1.69343 / 53.3 | element 2, asphere |
| 4 | 44.6733 | 7.746 | 1.85 / 27.03 | element 3 |
| 5 | 318.4789 | d5 | air |  |
| 6 | 108.1956 | 5.825 | 1.804 / 46.6 | element 4 |
| 7 | -62.4397 | 1.5 | 1.84666 / 23.8 | element 5 |
| 8 | -135.1571 | d8 | air |  |
| 9 | 39.6194 | 1.5 | 1.84666 / 23.8 | element 6 |
| 10 | 27.1969 | 9.538 | 1.603 / 65.44 | element 7 |
| 11 | -223.7185 | d11 | air |  |
| 12 | infinity | 2.115 | air | stop |
| 13 | -77.7324 | 1.3 | 1.83481 / 42.73 | element 8 |
| 14 | 186.4173 | 1.924 | air |  |
| 15 | -51.8167 | 1.3 | 1.801 / 34.92 | element 9 |
| 16 | 27.463 | 5.44 | 1.80809 / 22.74 | element 10 |
| 17 | -78.0293 | d17 | air |  |
| 18 | 273.2433 | 1.5 | 1.95 / 29.37 | element 11 |
| 19 | 29.671 | 6.516 | 1.59319 / 67.9 | element 12 |
| 20 | -41.4738 | d20 | air |  |
| 21 | 39.0977 | 6.5 | 1.48749 / 70.31 | element 13 |
| 22 | -208.2456 | d22 | air |  |
| 23 | -736.4795 | 8.5 | 1.55332 / 71.67 | element 14, asphere |
| 24 | -42.9142 | 6.153 | air |  |
| 25 | -34.6367 | 1.5 | 1.67798 / 54.89 | element 15 |
| 26 | 147.0962 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 2.64488E-06 | 7.93387E-10 | -2.18796E-13 | 2.18394E-15 | -6.349E-19 |
| 3 | 0 | -2.63676E-07 | -4.45738E-10 | 9.6101E-13 | -3.72624E-16 | 0 |
| 23 | 0 | -2.62769E-07 | 7.24281E-10 | -9.63646E-13 | -6.01683E-15 | 0 |
| 26 | 0 | 5.86678E-07 | 1.11104E-09 | 1.08716E-11 | -2.0506E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.69 | mm | 0.0668 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.13 deg, position 1 | 19.64 | mm | 0.393 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.18 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.33 | mm | 0.145 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
