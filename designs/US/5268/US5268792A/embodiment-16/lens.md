# Compact zoom lens for 35 mm film, f = 36.2 to 53 mm

- lens: US5268792A/embodiment-16
- source: US5268792A
- example: Sixteenth embodiment, Tables 16-A to 16-B
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Six glass lenses, like the fourteenth embodiment with
other glasses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.

## System

- Object at infinity.
- Stop: surface 8, diameter 7.7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | VAS_1 | VAS_2 | VAS_3 | VAS_4 |
|---|---|---|---|---|
| 1 | 7.32 | 1.908 | 13.758 | 5.613 |
| 2 | 0.945 | 1.908 | 12.554 | 16.458 |
| 3 | 3.857 | 1.908 | 12.947 | 10.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.148 | 1.3 | 1.57086 / 63.1 | PCD2 |
| 2 | 61.193 | VAS_1 | air |  |
| 3 | 75.049 | 3.6 | 1.60718 / 38.0 | F5 |
| 4 | -31.097 | VAS_2 | air |  |
| 5 | 11.907 | 4 | 1.57086 / 63.1 | PCD2 |
| 6 | -32.563 | 1 | 1.74707 / 27.8 | FD13 |
| 7 | 32.563 | 2.402 | air |  |
| 8 | infinity | VAS_3 | air | aperture stop |
| 9 | -7.833 | 1.2 | 1.6998 / 55.5 | LAC14 |
| 10 | -13.43 | 0.2 | air |  |
| 11 | 1405.963 | 3.8 | 1.7231 / 29.5 | FD1 |
| 12 | -52.074 | VAS_4 | air |  |
| 13 | infinity | 6.895 | air | flat without glass, in front of the film |

Materials are index / Abbe number. The remarks have the names of the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance, paraxial, behind the last surface | position 1 | 6.895 | mm | 0.25 | printed | Table 16-A, last thickness |
| image_2 | image distance, paraxial, behind the last surface | position 2 | 6.895 | mm | 0.25 | printed | Table 16-A, last thickness |
| image_3 | image distance, paraxial, behind the last surface | position 3 | 6.895 | mm | 0.25 | printed | Table 16-A, last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. The tables of the other embodiments show that the patent calculates with
  them. No focal lengths are printed for this embodiment.
- The patent has two more positions with the first lens of the middle group moved for a near object:
  VAS_1 9.001, VAS_2 0.227, VAS_3 13.758, VAS_4 5.613; VAS_1 2.598, VAS_2 0.227, VAS_3 12.554, VAS_4
  16.458. The object distance is not printed, so they are left out here.
- Focal lengths calculated from the table: 36.20, 53.00, 43.99 mm.
- Stop: the diameter is the printed clear aperture of surface 8.
- The table was read by an AI from the text of the patent and traced before it was taken.
