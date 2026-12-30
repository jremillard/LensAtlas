# Compact zoom lens for 35 mm film, f = 39.1 to 87.9 mm

- lens: US5268792A/embodiment-3
- source: US5268792A
- example: Third embodiment, Tables 3-A to 3-C
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Five plastic lenses: two negative ones in front, two
positive ones in the middle and a negative one behind. A triple zoom range, but the patent says that
the color correction at the short end is poor, so it is for a narrow range of colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, diameter 10.4.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: see the notes. The last thickness is the paraxial focus of position 1.

| position | VAS_1 | VAS_2 |
|---|---|---|
| 1 | 3.056 | 14.288 |
| 2 | 0.999 | 9.179 |
| 3 | 0.4 | 7.931 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.603 | 1.5 | 1.59529 / 30.9 | KPOLYSTY, asphere |
| 2 | 25.305 | 2.408 | air |  |
| 3 | -21.027 | 1.3 | 1.539 / 50.0 | KPUV |
| 4 | 37.822 | VAS_1 | air | asphere |
| 5 | 14.122 | 3.9 | 1.49354 / 57.4 | KACRYLIC, asphere |
| 6 | -34.544 | 0.149 | air |  |
| 7 | 38.447 | 3.4 | 1.49354 / 57.4 | KACRYLIC |
| 8 | -44.39 | 4.505 | air | asphere |
| 9 | infinity | VAS_2 | air | aperture stop |
| 10 | -8.58 | 1.93 | 1.49354 / 57.4 | KACRYLIC |
| 11 | -14.985 | 17.38371 | air | asphere |

Materials are index / Abbe number. The remarks have the names of the patent.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.877E-05 | -1.303E-07 | -7.509E-10 | -2.246E-12 | -7.946E-14 | -5.693E-15 |
| 4 | 0 | -1.066E-04 | -4.836E-07 | 2.081E-09 | -6.14E-11 | -1.798E-12 | -2.293E-14 |
| 5 | 0 | -1.79E-04 | -7.582E-07 | -4.329E-09 | -2.996E-11 | -8.389E-13 | -5.785E-14 |
| 8 | 0 | -2.344E-05 | -1.263E-06 | 6.102E-09 | -3.576E-11 | -6.482E-12 | 8.306E-14 |
| 11 | 0 | 3.162E-07 | 3.96E-07 | -9.166E-09 | 4.786E-11 | 7.227E-13 | -7.425E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_3 | image distance | position 3 | 63.225 | mm | 0.5 | printed | Table 3-A, last thickness |
| image_1 | image distance | position 1 | 17.3 | mm | 0.2 | printed | text, "minimum BFL" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. The tables of the other embodiments show that the patent calculates with
  them. No focal lengths are printed for this embodiment.
- KPOLYSTY and KPUV are plastics of Kodak without data in the patent. The indexes 1.59529
  (polystyrene at the e line) and 1.539 were calculated from the three printed focal lengths of the
  first embodiment. They fit the third one too: it then has its smallest image distance of 17.4
  (17.3 in the text) and the printed 63.2 at the long end.
- The radius of surface 4 is printed as "37,822".
- Focal lengths calculated from the table: 39.12, 70.29, 87.91 mm.
- Distance of the paraxial image behind the last surface: 17.38, 47.55, 63.49 mm at the three
  positions.
- Stop: the diameter is the printed clear aperture of surface 9.
- The table was read by an AI from the text of the patent and traced before it was taken.
