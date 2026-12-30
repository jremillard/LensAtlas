# Compact zoom lens for 35 mm film, f = 38.8 to 68.6 mm

- lens: US5268792A/embodiment-2
- source: US5268792A
- example: Second embodiment, Tables 2-A to 2-C
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8 to 68.58
- f_number: 4.4 to 7.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Four plastic lenses. The middle group has two positive
lenses, each lens has one aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, diameter 7.7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | VAS_1 | VAS_2 | BFL |
|---|---|---|---|---|---|
| 1 | 38.8 | 4.4 | 2.882 | 13.935 | 11.0983 |
| 2 | 50.08 | 5.6 | 1.709 | 11.205 | 20.4615 |
| 3 | 68.58 | 7.2 | 0.4 | 8.84 | 34.897 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.804 | 1.3 | 1.59529 / 30.9 | KPOLYSTY |
| 2 | 117.174 | VAS_1 | air | asphere |
| 3 | 16.353 | 3.9 | 1.49354 / 57.4 | ACRYLIC, asphere |
| 4 | -34.328 | 0.57 | air |  |
| 5 | 44.251 | 3.4 | 1.49354 / 57.4 | ACRYLIC |
| 6 | -55.618 | VAS_2 | air | asphere |
| 7 | infinity | 7.249 | air | aperture stop |
| 8 | -9.801 | 1.93 | 1.49354 / 57.4 | ACRYLIC |
| 9 | -24.687 | BFL | air | asphere |

Materials are index / Abbe number. The remarks have the names of the patent.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.745E-05 | -2.177E-07 | 2.162E-09 | -4.515E-12 | -1.463E-13 | 3.018E-16 |
| 3 | 0 | -8.042E-05 | -3.442E-07 | -3.732E-10 | 1.163E-11 | 3.655E-13 | -6.877E-15 |
| 6 | 0 | 2.698E-05 | -8.546E-07 | 1.232E-08 | 5.41E-12 | -5.623E-12 | 6.274E-14 |
| 9 | 0 | -1.592E-05 | 5.291E-07 | -8.063E-09 | 9.649E-12 | 5.651E-13 | -3.282E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8 | mm | 0.155 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 50.08 | mm | 0.2 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 68.58 | mm | 0.274 | printed | table of the variable distances |
| bf_1 | back focal length | position 1 | 11.0983 | mm | 0.25 | printed | zoom table |
| bf_2 | back focal length | position 2 | 20.4615 | mm | 0.25 | printed | zoom table |
| bf_3 | back focal length | position 3 | 34.897 | mm | 0.25 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. With them the printed focal lengths follow to four digits; with those of
  the d line they are up to 0.6 percent off. So the patent calculates with the e line.
- KPOLYSTY is a plastic of Kodak without data in the patent. The index of polystyrene at the e line,
  1.59529, is taken; it also follows from the focal lengths of the first embodiment.
- The space behind the stop is printed as 14.840. With this the focal length would be 29.7 instead
  of 38.80. The value 7.249 is calculated: it is the only change of one number that gives the three
  printed focal lengths and the three printed image distances, and the light on the axis then comes
  together within 0.004 mm. So the stop stands 7.249 in front of surface 8.
- Stop: the diameter is the printed clear aperture of surface 7.
- The table was read by an AI from the text of the patent and traced before it was taken.
