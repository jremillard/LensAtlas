# Compact zoom lens for 35 mm film, f = 29 to 38.6 mm

- lens: US5268792A/embodiment-12
- source: US5268792A
- example: Twelfth embodiment, Tables 12-A to 12-C
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Six lenses. The rear lens is plastic with one aspheric
surface. The stop moves with the middle group.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, diameter 7.8.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | VAS_1 | VAS_2 | VAS_3 |
|---|---|---|---|
| 1 | 2.351 | 15.657 | 6 |
| 2 | 0.963 | 13.467 | 15.066 |
| 3 | 1.689 | 14.601 | 9.843 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.281 | 1 | 1.71615 / 53.9 | LAC8 |
| 2 | -77.986 | 1.1 | air |  |
| 3 | -18.509 | 1 | 1.48914 / 70.4 | FC5 |
| 4 | 125.143 | VAS_1 | air |  |
| 5 | 66.113 | 1.933 | 1.58563 / 46.5 | BAF3 |
| 6 | -19.864 | 0.2 | air |  |
| 7 | 13.664 | 3 | 1.51872 / 64.2 | BSC7 |
| 8 | -13.716 | 2.5 | 1.81265 / 25.5 | FD6 |
| 9 | -32.071 | 0.5 | air |  |
| 10 | infinity | VAS_2 | air | aperture stop |
| 11 | -7.949 | 1.2 | 1.49354 / 57.4 | ACRYLIC |
| 12 | -13.964 | VAS_3 | air | asphere |
| 13 | infinity | 4.1 | air | flat without glass, in front of the film |

Materials are index / Abbe number. The remarks have the names of the patent.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0 | -1.575E-05 | -3.731E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance, paraxial, behind the last surface | position 1 | 4.1 | mm | 1.3 | printed | Table 12-A, last thickness |
| image_2 | image distance, paraxial, behind the last surface | position 2 | 4.1 | mm | 1.3 | printed | Table 12-A, last thickness |
| image_3 | image distance, paraxial, behind the last surface | position 3 | 4.1 | mm | 1.3 | printed | Table 12-A, last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. The tables of the other embodiments show that the patent calculates with
  them. No focal lengths are printed for this embodiment.
- Focal lengths calculated from the table: 29.00, 38.61, 33.00 mm.
- The last space is printed as 4.100, but the image lies 5.1 to 5.3 behind the flat surface at all
  three positions, as in the similar embodiments 9 to 11, where 5.0 is printed. The printed number
  is kept in the table.
- Stop: the diameter is the printed clear aperture of surface 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
