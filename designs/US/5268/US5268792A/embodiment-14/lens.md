# Compact zoom lens for 35 mm film, f = 36.2 to 53 mm

- lens: US5268792A/embodiment-14
- source: US5268792A
- example: Fourteenth embodiment, Tables 14-A to 14-B
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.201 to 53.005
- f_number: 4.5 to 5.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Kodak for a small film camera. A negative, a positive and a negative group all move,
and the last one does most of the zooming. Six glass lenses, all spherical. The last group has a
large positive lens near the film. The first lens of the middle group moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is at the d line.

## System

- Object at infinity.
- Stop: surface 8, diameter 8.2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | VAS_1 | VAS_2 | VAS_3 | VAS_4 |
|---|---|---|---|---|---|---|
| 1 | 36.201 | 4.5 | 7.228 | 1.558 | 15.366 | 4.1 |
| 2 | 53.005 | 5.8 | 1.913 | 1.558 | 13.534 | 16.614 |
| 3 | 44.01 | 5.1 | 4.362 | 1.558 | 14.109 | 10.378 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.554 | 1.3 | 1.59142 / 61.2 | BAC05 |
| 2 | 55.013 | VAS_1 | air |  |
| 3 | 113.511 | 2.7 | 1.77621 / 49.6 | TAF1 |
| 4 | -31.761 | VAS_2 | air |  |
| 5 | 12.136 | 3.7 | 1.48914 / 70.4 | FC5 |
| 6 | -29.225 | 1 | 1.65222 / 33.8 | FD2 |
| 7 | 38.755 | 3.348 | air |  |
| 8 | infinity | VAS_3 | air | aperture stop |
| 9 | -8.541 | 1.2 | 1.71615 / 53.9 | LAC8 |
| 10 | -14.147 | 0.2 | air |  |
| 11 | 310.334 | 4.4 | 1.57829 / 41.5 | FL7 |
| 12 | -48.348 | VAS_4 | air |  |
| 13 | infinity | 6.909 | air | flat without glass, in front of the film |

Materials are index / Abbe number. The remarks have the names of the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.201 | mm | 0.145 | printed | table of the variable distances |
| f_2 | focal length | position 2 | 53.005 | mm | 0.212 | printed | table of the variable distances |
| f_3 | focal length | position 3 | 44.01 | mm | 0.176 | printed | table of the variable distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names without indexes. The indexes are those of the Hoya glasses (and of
  acrylic) for the e line. With them the printed focal lengths follow to four digits; with those of
  the d line they are up to 0.6 percent off. So the patent calculates with the e line.
- The patent has two more positions with the first lens of the middle group moved for a near object:
  VAS_1 8.559, VAS_2 0.227, VAS_3 15.366, VAS_4 4.1, focal length 33.534; VAS_1 3.252, VAS_2 0.227,
  VAS_3 13.534, VAS_4 16.614, focal length 47.794. The object distance is not printed, so they are
  left out here.
- The paraxial image lies up to 0.25 behind the film. The best focus with the full aperture is there
  within 0.2 mm.
- Stop: the diameter is the printed clear aperture of surface 8.
- The table was read by an AI from the text of the patent and traced before it was taken.
