# Zoom lens, 8 elements, 28.09 to 48.06 mm

- lens: US4413887A/embodiment-5
- source: US4413887A
- example: Embodiment 5 in text.md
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
| 1 | 28.09 | 37.6 | 24.6 | 38.05202 |
| 2 | 48.06 | 24.2 | 1.6 | 51.74979 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.454 | 3.5 | 1.51825 / 64.15 | element 1 |
| 2 | -861.816 | 0.1 | air |  |
| 3 | 107.246 | 1.46 | 1.64368 / 56.93 | element 2 |
| 4 | 18.249 | 9.42 | air |  |
| 5 | -70.215 | 1.2 | 1.64368 / 56.93 | element 3 |
| 6 | 42.396 | 1.39 | air |  |
| 7 | 35.023 | 4.5 | 1.80401 / 42.24 | element 4 |
| 8 | -496.198 | d8 | air |  |
| 9 | 46.961 | 6.3 | 1.61377 / 55.92 | element 5 |
| 10 | -59.252 | 0.4 | air |  |
| 11 | 19.829 | 2.64 | 1.6177 / 51.17 | element 6 |
| 12 | 53.772 | 3.28 | air |  |
| 13 | -69.625 | 7.85 | 1.79177 / 26.22 | element 7 |
| 14 | 20.092 | 2.12 | air |  |
| 15 | 72.179 | 3.44 | 1.64268 / 44.88 | element 8 |
| 16 | -26.476 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.09 | mm | 1.75 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 48.06 | mm | 1.75 | printed | Embodiment 5 in text.md |
| f_F | focal length of the front group | surfaces 1 to 8 | -46.872 | mm | 0.1 | printed | Embodiment 5 in text.md |
| f_R | focal length of the rear group | surfaces 9 to 16 | 34.828 | mm | 0.4 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed longest focal length is 48.06. The table gives 46.67. The two groups have the printed
  focal lengths, so the lens data are right.
- The rear group has 34.48 in the calculation, 34.828 in print.
- The text does not give the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
