# Zoom lens, 8 elements, 28.09 to 47.5 mm

- lens: US4413887A/embodiment-8
- source: US4413887A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.09 to 47.5
- half_field_deg: 37.6 to 24.4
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
| 1 | 28.09 | 37.6 | 23.43 | 37.70218 |
| 2 | 47.5 | 24.4 | 0.4 | 51.9373 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.314 | 3.86 | 1.48749 / 70.15 | element 1 |
| 2 | -222 | 0.1 | air |  |
| 3 | 311.605 | 1.25 | 1.691 / 54.84 | element 2 |
| 4 | 18.385 | 8.57 | air |  |
| 5 | -67.036 | 1.65 | 1.691 / 54.84 | element 3 |
| 6 | 65.522 | 1.12 | air |  |
| 7 | 39.146 | 5.1 | 1.79952 / 42.24 | element 4 |
| 8 | -175.987 | d8 | air |  |
| 9 | 46.836 | 6.87 | 1.62299 / 58.14 | element 5 |
| 10 | -71.855 | 0.1 | air |  |
| 11 | 19.837 | 3.14 | 1.62299 / 58.14 | element 6 |
| 12 | 46.162 | 4.31 | air |  |
| 13 | -77.407 | 6.94 | 1.78472 / 25.7 | element 7 |
| 14 | 19.549 | 1 | air |  |
| 15 | 52.302 | 3.23 | 1.72342 / 38.03 | element 8 |
| 16 | -33.197 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.09 | mm | 0.1 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 47.5 | mm | 0.1 | printed | Embodiment 8 in text.md |
| f_F | focal length of the front group | surfaces 1 to 8 | -46.498 | mm | 0.1 | printed | Embodiment 8 in text.md |
| f_R | focal length of the rear group | surfaces 9 to 16 | 34.168 | mm | 0.1 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text does not give the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
