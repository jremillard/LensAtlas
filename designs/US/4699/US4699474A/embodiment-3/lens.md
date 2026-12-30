# Zoom lens, 15 elements, 12 to 72 mm, f/1.4

- lens: US4699474A/embodiment-3
- source: US4699474A
- example: Embodiment 3 in text.md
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
- Stop: 2.025 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 12 | 1.363 | 23.598 | 7.363 | 17.77764 |
| 2 | 28.73 | 16.457 | 6.871 | 8.997 | 17.77713 |
| 3 | 72 | 25.74 | 5.456 | 1.129 | 17.77539 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.554 | 2 | 1.80518 / 25.5 | element 1 |
| 2 | 42.037 | 9.92 | 1.58913 / 61.3 | element 2 |
| 3 | -252.835 | 0.2 | air |  |
| 4 | 36.726 | 7.6 | 1.62041 / 60.3 | element 3 |
| 5 | 156.819 | d5 | air |  |
| 6 | 201.467 | 0.95 | 1.6968 / 55.5 | element 4 |
| 7 | 15.045 | 4.4 | air |  |
| 8 | -29.076 | 0.8 | 1.6968 / 55.5 | element 5 |
| 9 | 18.313 | 3.3 | 1.80518 / 25.5 | element 6 |
| 10 | 281.742 | d10 | air |  |
| 11 | -20.96 | 0.9 | 1.58913 / 61.3 | element 7 |
| 12 | -116.907 | d12 | air |  |
| 13 | -154.313 | 3 | 1.58913 / 61.3 | element 8 |
| 14 | -27.872 | 0.15 | air |  |
| 15 | 89.991 | 2.3 | 1.58913 / 61.3 | element 9 |
| 16 | -106.526 | 4.05 | air |  |
| 17 | 21.799 | 4.35 | 1.5168 / 64.2 | element 10 |
| 18 | -863.583 | 0.4 | air |  |
| 19 | 48.323 | 2.2 | 1.5168 / 64.2 | element 11 |
| 20 | 133.443 | 1.5 | air |  |
| 21 | -52.37 | 1.24 | 1.80518 / 25.5 | element 12 |
| 22 | 418.104 | 11.11 | air |  |
| 23 | 202.19 | 1.1 | 1.80518 / 25.5 | element 13 |
| 24 | 19.487 | 3.31 | air |  |
| 25 | 43.534 | 2.8 | 1.6968 / 55.5 | element 14 |
| 26 | -28.974 | 0.12 | air |  |
| 27 | 16.557 | 2.4 | 1.6968 / 55.5 | element 15 |
| 28 | 29.168 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 28.73 | mm | 0.115 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the fourth and the fifth lens unit, which is between
  surfaces 16 and 17, without a distance. The middle of the space is taken.
- The patent draws its curves with a glass plate of 6 mm (index 1.51680) in front of the image. It
  is not in the table and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
