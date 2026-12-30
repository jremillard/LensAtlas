# Compact zoom lens for 35 mm film, f = 38.8 to 61.6 mm

- lens: US5268792A/embodiment-17
- source: US5268792A
- example: Seventeenth embodiment, Tables 17-A to 17-B
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Four glass lenses, all spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.

## System

- Object at infinity.
- Stop: surface 7, diameter 7.1.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: see the notes. The last thickness is the paraxial focus of position 1.

| position | VAS_1 | VAS_2 |
|---|---|---|
| 1 | 26.462 | 17.149 |
| 2 | 16.958 | 16.107 |
| 3 | 10.48 | 15.429 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.552 | 2 | 1.48914 / 70.4 | FC5 |
| 2 | 59.653 | VAS_1 | air |  |
| 3 | 15.733 | 5 | 1.51978 / 52.2 | CF6 |
| 4 | -12.148 | 1 | 1.70444 / 30.0 | FD15 |
| 5 | -35.063 | 1.809 | air |  |
| 6 | infinity | 2.614 | air | flat without glass, printed with a clear aperture |
| 7 | infinity | VAS_2 | air | aperture stop |
| 8 | -9.251 | 1.9 | 1.48914 / 70.4 | FC5 |
| 9 | -16.393 | 18.83314 | air |  |

Materials are index / Abbe number. The remarks have the names of the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_3 | image distance | position 3 | 32.448 | mm | 0.2 | printed | Table 17-A, last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. The tables of the other embodiments show that the patent calculates with
  them. No focal lengths are printed for this embodiment.
- Focal lengths calculated from the table: 38.80, 49.99, 61.63 mm.
- Distance of the paraxial image behind the last surface: 18.83, 25.79, 32.58 mm at the three
  positions.
- Stop: the diameter is the printed clear aperture of surface 7.
- The table was read by an AI from the text of the patent and traced before it was taken.
