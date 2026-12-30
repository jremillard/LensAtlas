# Compact zoom lens for 35 mm film, f = 38.8 to 68.6 mm

- lens: US5268792A/embodiment-8
- source: US5268792A
- example: Eighth embodiment, Tables 8-A to 8-B
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.804 to 68.638
- f_number: 4.6 to 7.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Five glass lenses, all spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.

## System

- Object at infinity.
- Stop: surface 9, diameter 7.9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | VAS_1 | VAS_2 | BFL |
|---|---|---|---|---|---|
| 1 | 38.804 | 4.6 | 12.341 | 12.939 | 15.403 |
| 2 | 50.006 | 5.6 | 6.662 | 11.611 | 23.357 |
| 3 | 68.638 | 7.2 | 0.59 | 10.869 | 35.01 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.163 | 1.7 | 1.79015 / 43.9 | NBFD11 |
| 2 | 146.318 | VAS_1 | air |  |
| 3 | 34.987 | 3.769 | 1.68081 / 55.5 | LAC12 |
| 4 | -17115.91 | 13.982 | air |  |
| 5 | 14.296 | 4.939 | 1.51872 / 64.2 | BSC7 |
| 6 | -14.296 | 1 | 1.57829 / 41.5 | FL7 |
| 7 | 92.255 | 1.876 | air |  |
| 8 | infinity | 1.614 | air | flat without glass, printed with a clear aperture |
| 9 | infinity | VAS_2 | air | aperture stop |
| 10 | -8.671 | 1.9 | 1.48914 / 70.4 | FC5 |
| 11 | -15.783 | BFL | air |  |

Materials are index / Abbe number. The remarks have the names of the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.804 | mm | 0.155 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 50.006 | mm | 0.2 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 68.638 | mm | 0.275 | printed | table of the variable distances |
| bf_1 | back focal length | position 1 | 15.403 | mm | 0.25 | printed | zoom table |
| bf_2 | back focal length | position 2 | 23.357 | mm | 0.25 | printed | zoom table |
| bf_3 | back focal length | position 3 | 35.01 | mm | 0.25 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. With them the printed focal lengths follow to four digits; with those of
  the d line they are up to 0.6 percent off. So the patent calculates with the e line.
- The radius of surface 3 is printed as -34.987. With this the lens has a negative focal length.
  With +34.987 all three printed focal lengths follow to four digits.
- Stop: the diameter is the printed clear aperture of surface 9.
- The table was read by an AI from the text of the patent and traced before it was taken.
