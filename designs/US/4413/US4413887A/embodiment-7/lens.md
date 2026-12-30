# Zoom lens, 8 elements, 28.09 to 48.06 mm

- lens: US4413887A/embodiment-7
- source: US4413887A
- example: Embodiment 7 in text.md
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
| 1 | 28.09 | 37.6 | 23.56 | 37.53455 |
| 2 | 48.06 | 24.2 | 1.11 | 51.10531 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.685 | 3.47 | 1.51825 / 64.15 | element 1 |
| 2 | 5283.2 | 0.1 | air |  |
| 3 | 100.244 | 1.7 | 1.68082 / 55.33 | element 2 |
| 4 | 17.968 | 8.9 | air |  |
| 5 | -64.869 | 1.7 | 1.68082 / 55.33 | element 3 |
| 6 | 57.54 | 1.28 | air |  |
| 7 | 37.798 | 4.44 | 1.80401 / 42.24 | element 4 |
| 8 | -323.157 | d8 | air |  |
| 9 | 45.023 | 7.79 | 1.61634 / 56.36 | element 5 |
| 10 | -60.844 | 0.39 | air |  |
| 11 | 20.282 | 2.64 | 1.61022 / 49.29 | element 6 |
| 12 | 73.663 | 3.13 | air |  |
| 13 | -66.564 | 7.33 | 1.79177 / 26.22 | element 7 |
| 14 | 20.131 | 2.1 | air |  |
| 15 | 126.961 | 3.37 | 1.68613 / 44.65 | element 8 |
| 16 | -26.715 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.09 | mm | 1.75 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 48.06 | mm | 1.75 | printed | Embodiment 7 in text.md |
| f_F | focal length of the front group | surfaces 1 to 8 | -46.404 | mm | 0.1 | printed | Embodiment 7 in text.md |
| f_R | focal length of the rear group | surfaces 9 to 16 | 34.134 | mm | 0.1 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed longest focal length is 48.06. The table gives 46.47. The two groups have the printed
  focal lengths, so the lens data are right.
- The text does not give the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
