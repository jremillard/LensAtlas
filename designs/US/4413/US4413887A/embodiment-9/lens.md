# Zoom lens, 8 elements, 28.09 to 47.5 mm

- lens: US4413887A/embodiment-9
- source: US4413887A
- example: Embodiment 9 in text.md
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
| 1 | 28.09 | 37.6 | 23.4 | 37.69034 |
| 2 | 47.5 | 24.4 | 0.37 | 51.91958 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.898 | 3.89 | 1.49831 / 65.03 | element 1 |
| 2 | -233.499 | 0.1 | air |  |
| 3 | 377.021 | 1.25 | 1.6968 / 55.52 | element 2 |
| 4 | 19.288 | 8.76 | air |  |
| 5 | -97.151 | 1.64 | 1.6968 / 55.52 | element 3 |
| 6 | 53.184 | 1.54 | air |  |
| 7 | 37.855 | 5.05 | 1.8061 / 40.95 | element 4 |
| 8 | -366.117 | d8 | air |  |
| 9 | 41.265 | 5.98 | 1.62041 / 60.27 | element 5 |
| 10 | -76.125 | 0.1 | air |  |
| 11 | 20.625 | 2.87 | 1.62041 / 60.27 | element 6 |
| 12 | 53.136 | 4.31 | air |  |
| 13 | -67.244 | 6.85 | 1.7847 / 26.22 | element 7 |
| 14 | 19.866 | 1.28 | air |  |
| 15 | 67.611 | 3.35 | 1.72342 / 38.03 | element 8 |
| 16 | -30.241 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.09 | mm | 0.1 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 47.5 | mm | 0.1 | printed | Embodiment 9 in text.md |
| f_F | focal length of the front group | surfaces 1 to 8 | -46.498 | mm | 0.1 | printed | Embodiment 9 in text.md |
| f_R | focal length of the rear group | surfaces 9 to 16 | 34.168 | mm | 0.1 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text does not give the F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
