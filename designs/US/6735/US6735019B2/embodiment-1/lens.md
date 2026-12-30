# Eyepiece, 7 elements, 20 to 8.3 mm

- lens: US6735019B2/embodiment-1
- source: US6735019B2
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20 to 8.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by PENTAX Corporation from the patent "Zoom eyepiece optical system". It has 7 elements
with spherical surfaces only. The focal length is 20 to 8.3 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of -28.81 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- No image: the light leaves at -1 diopter, as if from a point 1 m in front of the eye. The last
  thickness is the distance to the eye.

| position | focal length | F-number | half field (deg) | d2 | d5 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | not given | not given | 13.81 | 13.62 | 24.45 | 10 |
| 2 | 12.43 | not given | not given | 9.33 | 28.29 | 14.26 | 10 |
| 3 | 8.3 | not given | not given | 6.83 | 43.85 | 1.2 | 16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.89 | 1.51633 / 64.1 | element 1 |
| 2 | -51.82 | d2 | air |  |
| 3 | -14.686 | 3.63 | 1.84666 / 23.8 | element 2 |
| 4 | -9.846 | 1.63 | 1.51454 / 54.7 | element 3 |
| 5 | 22.255 | d5 | air |  |
| 6 | -557.272 | 2.07 | 1.84666 / 23.8 | element 4 |
| 7 | 24.314 | 12.82 | 1.6968 / 55.5 | element 5 |
| 8 | -24.314 | 0.5 | air |  |
| 9 | 44.954 | 5.5 | 1.60311 / 60.7 | element 6 |
| 10 | -78.378 | d10 | air |  |
| 11 | 22.663 | 3.24 | 1.51633 / 64.1 | element 7 |
| 12 | 40.549 | d12 | air | to the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.43 | mm | 0.0497 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 8.3 | mm | 0.0332 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: the index of element 2 is 1.84666, the patent text has 1.51633 with 64.1, the
  numbers of element 1. With 1.84666 all three focal lengths follow (20.002, 12.438 and 8.301). The
  Abbe number 23.8 belongs to this glass; it is not proven.
- Eyepiece. The patent prints an object distance of 28.81. The light leaves near the printed -1
  diopter (-1.10 to -1.43) only if this point, the image of the objective, lies behind surface 1. So
  the object distance is negative here.
