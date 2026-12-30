# Camera lens, 3 elements, 18 mm

- lens: US12517419B2/table-19
- source: US12517419B2
- example: Table 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 3 elements and 4 aspheric surfaces. The focal length is 18 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image: surface 14, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.762 | 2 | 1.537 / 55.7 | element 1, asphere |
| 3 | -12.024 | 0.1 | air | asphere |
| 4 | -13.438 | 0.898 | 1.620 / 25.9 | element 2, asphere |
| 5 | 6.244 | 0.1 | air | asphere |
| 6 | 4.317 | 1.145 | 2.119 / 17.0 | element 3 |
| 7 | 4.014 | 1 | air |  |
| 8 | infinity | 2.5 | 1.519 / 64.2 | filter or cover glass |
| 9 | infinity | 9.5 | 1.519 / 64.2 | filter or cover glass |
| 10 | infinity | 3 | 1.519 / 64.2 | filter or cover glass |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.21 | 1.519 / 64.2 | filter or cover glass |
| 13 | infinity | 0.114513 | air |  |
| 14 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0.33 | -1E-04 | -4E-05 |
| 3 | -8.07 | 2E-03 | -6E-05 |
| 4 | -33.071 | 3E-03 | -2E-04 |
| 5 | 2.896 | 4E-03 | -2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.099 for the last distance. There the rays do not meet: they come together
  0.1145 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rays in the inner 75 percent of the aperture meet within 18 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
