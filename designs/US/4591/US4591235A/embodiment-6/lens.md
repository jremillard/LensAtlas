# Zoom lens, 15 elements, 28.8 to 102 mm, f/3.6 to 4.6

- lens: US4591235A/embodiment-6
- source: US4591235A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 102
- f_number: 3.6 to 4.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 28.8 to 102 mm at f/3.6 to 4.6, with a
half field of 38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d13 | d18 | d23 | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 29.49 | 3.4 | 19 | 56.29766 | 38 |
| 2 | 55 | 4 | 9.91 | 18.28 | 10.2 | 65.09345 | not given |
| 3 | 102 | 4.6 | 0.8 | 40.44 | 1 | 74.29961 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.172 | 2.2 | 1.7725 / 49.8 | element 1 |
| 2 | 31.737 | 13.5 | air |  |
| 3 | -97.886 | 4.5 | 1.8075 / 35.5 | element 2 |
| 4 | -53.394 | 0.12 | air |  |
| 5 | -93.887 | 2 | 1.5168 / 64.1 | element 3 |
| 6 | 22.883 | 6.5 | 1.84666 / 23.9 | element 4 |
| 7 | 34.221 | d7 | air |  |
| 8 | 31.408 | 1.5 | 1.84666 / 23.9 | element 5 |
| 9 | 19.904 | 11 | 1.58913 / 61.1 | element 6 |
| 10 | -46.38 | 1.5 | 1.84666 / 23.9 | element 7 |
| 11 | -87.558 | 0.12 | air |  |
| 12 | 37.71 | 3.6 | 1.618 / 63.5 | element 8 |
| 13 | 111.66 | d13 | air |  |
| 14 | -125.384 | 3.5 | 1.80518 / 25.4 | element 9 |
| 15 | -26.547 | 1.1 | 1.7495 / 50 | element 10 |
| 16 | 286.185 | 1.5 | air |  |
| 17 | -49.005 | 1.1 | 1.7725 / 49.8 | element 11 |
| 18 | 84.645 | d18 | 1 | element 12 |
| 19 | -2177.9 | 4 | 1.5168 / 64.1 | element 13 |
| 20 | -33.967 | 0.12 | air |  |
| 21 | 62.142 | 7 | 1.5168 / 64.1 | element 14 |
| 22 | -25.886 | 1.4 | 1.85026 / 32.3 | element 15 |
| 23 | -52.697 | d23 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 6 in text.md |
| f_g1 | focal length, surfaces 1 to 7 |  | -40 | mm | 0.16 | printed | lens table of Embodiment 6 in text.md |
| f_g2 | focal length, surfaces 8 to 13 |  | 36.131 | mm | 0.1445 | printed | lens table of Embodiment 6 in text.md |
| f_g3 | focal length, surfaces 14 to 18 |  | -30.661 | mm | 0.1226 | printed | lens table of Embodiment 6 in text.md |
| f_g4 | focal length, surfaces 19 to 23 |  | 38.389 | mm | 0.1536 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a full angle of about 76 degrees at the wide end for the lenses of this
  invention, not for this table alone.
- One misprint of the patent text is corrected here: the radius of surface 1 is 82.172, the patent
  text has 87.172. With this number the printed focal length of the first group and of the whole
  lens follow at all positions.
- Stop: the text recommends a place at the third lens group, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
