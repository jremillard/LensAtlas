# Camera lens, 9 elements, -4.063 mm, f/2.8

- lens: US9488812B2/table-7
- source: US9488812B2
- example: Table 7, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.063
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Imaging optics". It has 9 elements and one aspheric surface. The
focal length is -4.063 mm at f/2.8, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.330586 | air |  |
| 3 | infinity | 0.0999981 | air | stop |
| 4 | 4.7924242 | 1.1967433 | 1.497 / 81.61 | element 1 |
| 5 | -1.013965 | 1.7822256 | 1.56883 / 56.04 | element 2 |
| 6 | -2.0859 | 0.6455099 | air |  |
| 7 | 22.0437595 | 2.3410094 | 1.84666 / 23.78 | element 3 |
| 8 | -8.996822 | 1.0534341 | air |  |
| 9 | -0.9485915 | 1.5898679 | 1.6968 / 55.46 | element 4 |
| 10 | -1.3216959 | 0.3701573 | air |  |
| 11 | -5.5587778 | 3.7374191 | 1.713 / 53.94 | element 5 |
| 12 | -8.3626145 | 4.241146 | air |  |
| 13 | 2.792356 | 2.1533553 | 1.497 / 81.61 | element 6 |
| 14 | -2.0953558 | 0.1026413 | air |  |
| 15 | 3.5431426 | 0.50001 | 1.70154 / 41.15 | element 7 |
| 16 | 1.7026495 | 0.954751 | air |  |
| 17 | -0.8004187 | 0.5014478 | 1.84666 / 23.78 | element 8 |
| 18 | -1.6741317 | 0.1064285 | air |  |
| 19 | 1.326102 | 2.1648015 | 1.713 / 53.94 | element 9 |
| 20 | 1.8840294 | 0.8440608 | air |  |
| 21 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.8992454 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A6 | A12 |
|---|---|---|---|
| 22 | 0 | 4E+00 | 1E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -4.063 | mm | 0.0163 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
