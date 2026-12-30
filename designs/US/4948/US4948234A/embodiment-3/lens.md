# Zoom lens, 14 elements, 9 to 27 mm, f/2.8

- lens: US4948234A/embodiment-3
- source: US4948234A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2.8
- half_field_deg: 25 to 9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 9 to 27 mm at f/2.8, with a half field of 25 to 9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 0.6 | 7.766 | 7.471 | 1.057527 |
| 2 | 15.6 | 2.8 | not given | 6.374 | 3 | 6.464 | 1.057346 |
| 3 | 27 | 2.8 | 9 | 11.038 | 3.5 | 1.3 | 1.057092 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.5222 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 14.1866 | 0.5 | air |  |
| 3 | 15.1032 | 6.7 | 1.6968 / 55.52 | element 2 |
| 4 | -211.4819 | d4 | air |  |
| 5 | 542.1463 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.7016 | d6 | air |  |
| 7 | -17.426 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 9.3794 | 1.8 | 1.84666 / 23.78 | element 5 |
| 9 | 179.7364 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 14.9978 | 2.4 | 1.7495 / 35.27 | element 6 |
| 12 | -19.1558 | 0.4 | air |  |
| 13 | -10.7133 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | -1239.6132 | 1.055 | air |  |
| 15 | 800.7773 | 1 | 1.84666 / 23.78 | element 8 |
| 16 | 15.2438 | 0.27 | air |  |
| 17 | 21.2668 | 3.7 | 1.7725 / 49.66 | element 9 |
| 18 | -12.2679 | 0.15 | air |  |
| 19 | 43.6182 | 1.9 | 1.6968 / 55.52 | element 10 |
| 20 | -52.8744 | 4.95 | air |  |
| 21 | infinity | 9.1 | 1.51633 / 64.15 | element 11 |
| 22 | infinity | 5.1 | 1.54771 / 62.83 | element 12 |
| 23 | infinity | 0.9 | air |  |
| 24 | infinity | 0.7 | 1.51633 / 64.15 | element 13 |
| 25 | infinity | 0.31 | air |  |
| 26 | infinity | 0.6 | 1.48749 / 70.2 | element 14 |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 15.6 | mm | 0.0624 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 9.2718), `f_2`
  (calculated 15.199), `f_3` (calculated 26.19). The spaces of all three embodiments give the same
  difference (3 %), and the image stays in place within 0.001 mm. So the tables are right and the
  printed focal lengths are rounded.
- The text prints r16 = -15.2438 mm. It is +15.2438 mm: only so the focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
