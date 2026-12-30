# Compact zoom lens for 35 mm film, f = 29 to 38.6 mm

- lens: US5268792A/embodiment-11
- source: US5268792A
- example: Eleventh embodiment, Tables 11-A to 11-B
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.003 to 38.607
- f_number: 4.6 to 5.79
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Six glass lenses, all spherical. The stop moves with the
middle group.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.

## System

- Object at infinity.
- Stop: surface 10, diameter 7.1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | VAS_1 | VAS_2 | VAS_3 |
|---|---|---|---|---|---|
| 1 | 29.003 | 4.6 | 1.785 | 11.865 | 6.572 |
| 2 | 38.607 | 5.79 | 0.587 | 10.283 | 14.819 |
| 3 | 33.004 | 5.11 | 1.209 | 11.114 | 10.049 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.413 | 1 | 1.6425 / 58.0 | LACL6 |
| 2 | 539.321 | 1.1 | air |  |
| 3 | -18.363 | 1 | 1.48914 / 70.4 | FC5 |
| 4 | 172.107 | VAS_1 | air |  |
| 5 | 29.116 | 1.933 | 1.51872 / 64.2 | BSC7 |
| 6 | -17.823 | 0.2 | air |  |
| 7 | 12.308 | 2.6 | 1.59142 / 61.2 | BACD5 |
| 8 | -14.03 | 5.44 | 1.8393 / 37.3 | NBFD10 |
| 9 | -83.692 | 0.392 | air |  |
| 10 | infinity | VAS_2 | air | aperture stop |
| 11 | -6.747 | 1.2 | 1.48914 / 70.4 | FC5 |
| 12 | -12.213 | VAS_3 | air |  |
| 13 | infinity | 5.003 | air | flat without glass, in front of the film |

Materials are index / Abbe number. The remarks have the names of the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.003 | mm | 0.116 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 38.607 | mm | 0.154 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 33.004 | mm | 0.132 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. With them the printed focal lengths follow to four digits; with those of
  the d line they are up to 0.6 percent off. So the patent calculates with the e line.
- No data of the old glass LACL6 were at hand. Its index 1.6425 was calculated from the printed
  focal lengths of this embodiment; embodiments 11 and 13 give the same value.
- The paraxial image lies up to 0.25 behind the film. The best focus with the full aperture is there
  within 0.2 mm.
- Stop: the diameter is the printed clear aperture of surface 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
