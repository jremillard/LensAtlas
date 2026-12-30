# Zoom lens, 8 elements, 28.09 to 48.06 mm

- lens: US4413887A/embodiment-1
- source: US4413887A
- example: Embodiment 1 in text.md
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
| 1 | 28.09 | 37.6 | 23.69 | 37.45247 |
| 2 | 48.06 | 24.2 | 1.04 | 50.60972 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.858 | 2.89 | 1.51825 / 64.15 | element 1 |
| 2 | -5305.436 | 0.1 | air |  |
| 3 | 133.964 | 1.4 | 1.64129 / 55.38 | element 2 |
| 4 | 19.583 | 8.06 | air |  |
| 5 | -106.781 | 2.45 | 1.60548 / 60.7 | element 3 |
| 6 | 43.081 | 2.68 | air |  |
| 7 | 37.46 | 3.9 | 1.81077 / 40.95 | element 4 |
| 8 | 361.218 | d8 | air |  |
| 9 | 39.59 | 8.4 | 1.73234 / 54.68 | element 5 |
| 10 | -187.882 | 0.4 | air |  |
| 11 | 25.16 | 3.03 | 1.6177 / 51.17 | element 6 |
| 12 | -797.384 | 3.01 | air |  |
| 13 | -46.421 | 7.62 | 1.81265 / 25.43 | element 7 |
| 14 | 22.055 | 1.5 | air |  |
| 15 | 139.658 | 3.14 | 1.67133 / 41.93 | element 8 |
| 16 | -24.057 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.09 | mm | 1.75 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 48.06 | mm | 1.75 | printed | Embodiment 1 in text.md |
| f_F | focal length of the front group | surfaces 1 to 8 | -47.368 | mm | 0.1 | printed | Embodiment 1 in text.md |
| f_R | focal length of the rear group | surfaces 9 to 16 | 34.295 | mm | 0.1 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed longest focal length is 48.06. The table gives 46.32. The two groups have the printed
  focal lengths, so the lens data are right.
- The text does not give the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
