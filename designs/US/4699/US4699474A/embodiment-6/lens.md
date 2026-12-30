# Zoom lens, 15 elements, 11.7 to 70 mm, f/1.4

- lens: US4699474A/embodiment-6
- source: US4699474A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.7 to 70
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 11.7 to 70 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.9 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 11.7 | 1.198 | 26.102 | 5.054 | 17.88945 |
| 2 | 27.97 | 16.675 | 7.744 | 7.934 | 17.88949 |
| 3 | 70 | 26.328 | 4.783 | 1.243 | 17.88915 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.324 | 2 | 1.80518 / 25.5 | element 1 |
| 2 | 41.801 | 9.45 | 1.58913 / 61.3 | element 2 |
| 3 | -276.68 | 0.2 | air |  |
| 4 | 36.514 | 7.23 | 1.62041 / 60.3 | element 3 |
| 5 | 152.339 | d5 | air |  |
| 6 | 104.245 | 0.9 | 1.6968 / 55.5 | element 4 |
| 7 | 14.363 | 4.46 | air |  |
| 8 | -24.914 | 0.8 | 1.713 / 53.9 | element 5 |
| 9 | 20.873 | 3 | 1.84666 / 23.8 | element 6 |
| 10 | 264.523 | d10 | air |  |
| 11 | -18.08 | 0.92 | 1.5168 / 64.2 | element 7 |
| 12 | -68.102 | d12 | air |  |
| 13 | -71.861 | 2.65 | 1.6968 / 55.5 | element 8 |
| 14 | -26.171 | 0.25 | air |  |
| 15 | 83.417 | 2.8 | 1.5168 / 64.2 | element 9 |
| 16 | -61.319 | 3.8 | air |  |
| 17 | 20.681 | 4.35 | 1.5168 / 64.2 | element 10 |
| 18 | -2379.805 | 0.35 | air |  |
| 19 | 48.33 | 2.2 | 1.5168 / 64.2 | element 11 |
| 20 | 85.543 | 1.6 | air |  |
| 21 | -52.293 | 1.1 | 1.84666 / 23.8 | element 12 |
| 22 | 514.809 | 10.13 | air |  |
| 23 | -16939.679 | 1.1 | 1.80518 / 25.5 | element 13 |
| 24 | 20.318 | 2.9 | air |  |
| 25 | 45.662 | 2.85 | 1.713 / 53.9 | element 14 |
| 26 | -27.442 | 0.12 | air |  |
| 27 | 17.532 | 2.3 | 1.6968 / 55.5 | element 15 |
| 28 | 33.218 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.7 | mm | 0.0468 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 27.97 | mm | 0.112 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the fourth and the fifth lens unit, which is between
  surfaces 16 and 17, without a distance. The middle of the space is taken.
- The patent draws its curves with a glass plate of 6 mm (index 1.51680) in front of the image. It
  is not in the table and is left out.
- Misprint: the table prints the index 1.58193 for surface 2. With 1.58913, the glass of the other
  embodiments, the three focal lengths and one image distance follow, and the printed ratio F_I =
  4.58 F_w too.
- The table was read by an AI from the text of the patent and traced before it was taken.
