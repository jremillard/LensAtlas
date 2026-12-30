# Zoom lens, 15 elements, 200.02 to 390.03 mm, f/5.8 to 6.9

- lens: US6101045A/embodiment-8
- source: US6101045A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 200.02 to 390.03
- f_number: 5.8 to 6.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 200.02 to 390.03 mm at f/5.8 to 6.9. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 22. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d10 | d14 | d22 | d27 |
|---|---|---|---|---|---|---|
| 1 | 200.02 | 5.8 | 38.075 | 26.483 | 18.652 | 68.49403 |
| 2 | 300.01 | not given | 62.168 | 12.101 | 8.94 | 91.3895 |
| 3 | 390.03 | 6.9 | 78.409 | 3.801 | 0.999 | 107.6317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 261.642 | 2.5 | 1.7495 / 35.17 | element 1 |
| 2 | 108.759 | 0.1 | air |  |
| 3 | 108.759 | 8 | 1.4952 / 79.74 | element 2 |
| 4 | -207.571 | 0.2 | air |  |
| 5 | 96.329 | 7 | 1.48749 / 70.44 | element 3 |
| 6 | -265.736 | 2 | 1.66446 / 35.84 | element 4 |
| 7 | -2709.366 | 3 | air |  |
| 8 | -178.334 | 5 | 1.7569 / 31.79 | element 5 |
| 9 | -103.567 | 1.926 | 1.705 / 54.86 | element 6 |
| 10 | -207.712 | d10 | air |  |
| 11 | -83.651 | 1.4 | 1.6968 / 56.47 | element 7 |
| 12 | 64.171 | 4.35 | air |  |
| 13 | 87.3 | 2.4 | 1.7552 / 27.51 | element 8 |
| 14 | -366.027 | d14 | air |  |
| 15 | -100.969 | 1.5 | 1.84666 / 23.83 | element 9 |
| 16 | 50.672 | 2.7 | air |  |
| 17 | 413.244 | 3 | 1.5927 / 35.45 | element 10 |
| 18 | -58.845 | 1.4 | air |  |
| 19 | 92.379 | 2.4 | 1.54072 / 47.2 | element 11 |
| 20 | -117.153 | 0.1 | air |  |
| 21 | 49.906 | 4.5 | 1.48749 / 70.44 | element 12 |
| 22 | -53.703 | d22 | air |  |
| 23 | 159.038 | 1.2 | 1.7545 / 51.57 | element 13 |
| 24 | 31.715 | 3.3 | air |  |
| 25 | -222.323 | 3.2 | 1.67339 / 29.25 | element 14 |
| 26 | -28.417 | 1.21 | 1.6968 / 56.47 | element 15 |
| 27 | 550.903 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200.02 | mm | 0.8 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 390.03 | mm | 1.56 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has a plane surface 23 (the stop) at 11.113 behind surface 22, and three values of the
  space behind it. With both spaces no printed focal length comes out. With the second space alone
  the focal length is 200.01 and 390.0 as printed, and 300.0 for the first column, where 102.5 is
  printed. So the first column belongs to a setting of 300 mm that the patent does not name; the
  spaces for 102.5 mm are missing. The plane surface is left out.
- The settings are put in the order of the focal length. The one of 300 mm is calculated; its
  F-number is not printed.
- The place of the stop is not in the table. The text puts it between the third and the fourth
  group; surface 22 is the last one of the third group.
- The table was read by an AI from the text of the patent and traced before it was taken.
