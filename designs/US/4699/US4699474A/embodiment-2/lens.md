# Zoom lens, 15 elements, 12 to 72 mm, f/1.4

- lens: US4699474A/embodiment-2
- source: US4699474A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 12 to 72 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.12 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 12 | 1.158 | 24.27 | 7.086 | 18.19328 |
| 2 | 28.73 | 16.349 | 7.396 | 8.768 | 18.19306 |
| 3 | 72 | 25.709 | 5.442 | 1.363 | 18.19331 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.746 | 2 | 1.80518 / 25.5 | element 1 |
| 2 | 41.295 | 9.8 | 1.62041 / 60.3 | element 2 |
| 3 | -336.045 | 0.2 | air |  |
| 4 | 37.306 | 7.3 | 1.62041 / 60.3 | element 3 |
| 5 | 156.965 | d5 | air |  |
| 6 | 153.438 | 0.9 | 1.755 / 52.3 | element 4 |
| 7 | 15.429 | 4.43 | air |  |
| 8 | -27.502 | 0.75 | 1.713 / 53.9 | element 5 |
| 9 | 20.91 | 3.2 | 1.84666 / 23.8 | element 6 |
| 10 | 1064.952 | d10 | air |  |
| 11 | -20.479 | 0.9 | 1.58913 / 61.3 | element 7 |
| 12 | -110.815 | d12 | air |  |
| 13 | -65.467 | 2.7 | 1.58913 / 61.3 | element 8 |
| 14 | -26.181 | 0.1 | air |  |
| 15 | 115.874 | 2.6 | 1.58913 / 61.3 | element 9 |
| 16 | -55.621 | 4.24 | air |  |
| 17 | 20.258 | 4.65 | 1.5168 / 64.2 | element 10 |
| 18 | -1102.88 | 0.3 | air |  |
| 19 | 50.005 | 2.2 | 1.5168 / 64.2 | element 11 |
| 20 | 114.826 | 1.43 | air |  |
| 21 | -53.43 | 1.05 | 1.80518 / 25.5 | element 12 |
| 22 | 525.952 | 10.5 | air |  |
| 23 | 730.603 | 1.1 | 1.80518 / 25.5 | element 13 |
| 24 | 19.662 | 3.9 | air |  |
| 25 | 60.358 | 3 | 1.713 / 53.9 | element 14 |
| 26 | -29.22 | 0.12 | air |  |
| 27 | 17.401 | 2.5 | 1.713 / 53.9 | element 15 |
| 28 | 35.957 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 28.73 | mm | 0.115 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the fourth and the fifth lens unit, which is between
  surfaces 16 and 17, without a distance. The middle of the space is taken.
- The patent draws its curves with a glass plate of 6 mm (index 1.51680) in front of the image. It
  is not in the table and is left out.
- Misprint: the table prints 39.957 for radius 28. With 35.957 the three focal lengths come out as
  printed (within 0.03 %) and the image stays in one place. The printed ratios F_V = 2.68 F_w and
  f_1 = 1.73 F_V follow too; as printed the table gives 2.59 and 1.79.
- The table was read by an AI from the text of the patent and traced before it was taken.
