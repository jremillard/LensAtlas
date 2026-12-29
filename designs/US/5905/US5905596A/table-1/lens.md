# Telecentric projection lens for liquid crystal panels, f = 101.6 mm, F/3.86

- lens: US5905596A/table-1
- source: US5905596A
- example: Table I, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 3.86
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a video projector with liquid crystal panels, by Fuji Photo Optical. It is telecentric on
the side of the panels: the chief rays arrive there straight, so the color prism between lens and
panels works the same for the whole picture. Two groups of lenses move together to focus on screens
between 0.86 m and 6.45 m. The table runs from the screen to the panels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 26.32.
- Field: image heights up to 43.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d11 | d15 |
|---|---|---|---|
| 1 | 6450 | 56.297 | 45.956 |
| 2 | 2150 | 56.932 | 53.69 |
| 3 | 860 | 58.45 | 72.209 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.32 | 3.5 | 1.48749 / 70.2 |  |
| 2 | 27.601 | 21.235 | air |  |
| 3 | 96.697 | 3.5 | 1.48749 / 70.2 |  |
| 4 | 50.662 | 12.571 | air |  |
| 5 | 299.95 | 5.287 | 1.77250 / 49.6 |  |
| 6 | -93.375 | 5.982 | air |  |
| 7 | -48.34 | 9.53 | 1.62041 / 60.3 |  |
| 8 | -29.832 | 5 | 1.80518 / 25.4 |  |
| 9 | -38.864 | 0.5 | air |  |
| 10 | -453.73 | 5 | 1.74320 / 49.3 |  |
| 11 | -152.5 | d11 | air |  |
| 12 | -422.09 | 3.5 | 1.84666 / 23.8 |  |
| 13 | 96.759 | 7.499 | air |  |
| 14 | -299.47 | 6.242 | 1.74320 / 25.4 |  |
| 15 | -95.095 | d15 | air |  |
| 16 | 156.79 | 16.424 | 1.62041 / 60.3 |  |
| 17 | -218.49 | 9.25 | air |  |
| 18 | infinity | 63.715 | 1.51633 / 64.1 | prism block |
| 19 | infinity | 10.63741 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length, position 2 | 2 | 101.6 | mm | 0.41 | printed | text after Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius R_5 is printed as 249.950. With 299.950 the image stays in place within 0.1 mm for all
  three screen distances, as in the other two lenses, the focal length is 101.7 mm and the spherical
  aberration gets five times smaller. With 249.950 the image moves by 2.3 mm. So 299.950 is used.
- The printed focal length does not say for which screen distance it is. It fits the middle one,
  2.15 m.
- The image comes out 10.64, 10.66 and 10.75 mm behind the last surface for the three screen
  distances. The patent does not print this distance. The screen distance is counted from the first
  surface here.
- The patent gives the F-number 3.86 and an image size of 87 mm. The entrance pupil is the printed
  focal length divided by the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
