# Compact zoom lens for 35 mm film, f = 39 to 53 mm

- lens: US5268792A/embodiment-13
- source: US5268792A
- example: Thirteenth embodiment, Tables 13-A to 13-B
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 53
- f_number: 4.6 to 5.79
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Five glass lenses, all spherical. The first lens of the
middle group moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.

## System

- Object at infinity.
- Stop: surface 8, diameter 8.8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | VAS_1 | VAS_2 | VAS_3 | VAS_4 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.6 | 6.318 | 1.539 | 15.357 | 10.333 |
| 2 | 53 | 5.79 | 2.203 | 1.539 | 14.165 | 20.033 |
| 3 | 44 | 5.03 | 4.608 | 1.539 | 14.759 | 14.022 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.3 | 1.3 | 1.71615 / 53.9 | LAC8 |
| 2 | infinity | VAS_1 | air |  |
| 3 | -174.28 | 2.6 | 1.48914 / 70.4 | FC5 |
| 4 | -21.22 | VAS_2 | air |  |
| 5 | 14.62 | 3.5 | 1.6425 / 58.0 | LACL6 |
| 6 | -23.77 | 1 | 1.8393 / 37.3 | NBFD10 |
| 7 | 137.5 | 3.06 | air |  |
| 8 | infinity | VAS_3 | air | aperture stop |
| 9 | -8.285 | 1.6 | 1.48914 / 70.4 | FC5 |
| 10 | -13.377 | VAS_4 | air |  |
| 11 | infinity | 6.9 | air | flat without glass, in front of the film |

Materials are index / Abbe number. The remarks have the names of the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 44 | mm | 0.176 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. With them the printed focal lengths follow to four digits; with those of
  the d line they are up to 0.6 percent off. So the patent calculates with the e line.
- No data of the old glass LACL6 were at hand. Its index 1.6425 was calculated from the printed
  focal lengths of this embodiment; embodiments 11 and 13 give the same value.
- The patent has two more positions with the first lens of the middle group moved for a near object:
  VAS_1 7.539, VAS_2 0.311, VAS_3 15.357, VAS_4 10.333, focal length 36.512; VAS_1 3.51, VAS_2
  0.232, VAS_3 14.165, VAS_4 20.033, focal length 48.507. The object distance is not printed, so
  they are left out here.
- The paraxial image lies up to 0.25 behind the film. The best focus with the full aperture is there
  within 0.2 mm.
- Stop: the diameter is the printed clear aperture of surface 8.
- The table was read by an AI from the text of the patent and traced before it was taken.
