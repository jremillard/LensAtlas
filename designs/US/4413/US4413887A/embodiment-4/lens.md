# Zoom lens, 8 elements, 28.09 to 48.06 mm

- lens: US4413887A/embodiment-4
- source: US4413887A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.09 to 48.06
- half_field_deg: 37.6 to 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Olympus for 35 mm film with a negative front group and a positive rear
group, 28 to 48 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d8 | d16 |
|---|---|---|---|---|
| 1 | 28.09 | 37.6 | 23.36 | 37.43114 |
| 2 | 48.06 | 24.2 | 0.54 | 50.72103 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.467 | 3 | 1.51825 / 64.15 | element 1 |
| 2 | -1146.097 | 0.1 | air |  |
| 3 | 183.494 | 1.48 | 1.73234 / 54.68 | element 2 |
| 4 | 19.785 | 6.91 | air |  |
| 5 | -118.63 | 1.43 | 1.64254 / 60.09 | element 3 |
| 6 | 46.661 | 2.42 | air |  |
| 7 | 37.163 | 3.9 | 1.81077 / 40.95 | element 4 |
| 8 | -1947.67 | d8 | air |  |
| 9 | 37.763 | 9.18 | 1.73234 / 54.68 | element 5 |
| 10 | -96.398 | 0.4 | air |  |
| 11 | 26.13 | 2.69 | 1.6177 / 51.17 | element 6 |
| 12 | -515.202 | 2.39 | air |  |
| 13 | -39.463 | 7.33 | 1.79177 / 26.22 | element 7 |
| 14 | 22.145 | 2.1 | air |  |
| 15 | -279.593 | 3.14 | 1.67133 / 41.93 | element 8 |
| 16 | -20.941 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.09 | mm | 1.75 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 48.06 | mm | 1.75 | printed | Embodiment 4 in text.md |
| f_F | focal length of the front group | surfaces 1 to 8 | -47.411 | mm | 0.1 | printed | Embodiment 4 in text.md |
| f_R | focal length of the rear group | surfaces 9 to 16 | 34.287 | mm | 0.1 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed longest focal length is 48.06. The table gives 46.52. The two groups have the printed
  focal lengths, so the lens data are right.
- The text does not give the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
