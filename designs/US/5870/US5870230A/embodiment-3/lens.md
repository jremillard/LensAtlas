# Zoom lens, 15 elements, 61.6 to 234 mm, f/4.6 to 5.7

- lens: US5870230A/embodiment-3
- source: US5870230A
- example: Embodiment 3 (table 3) in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.6 to 234
- f_number: 4.6 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 61.6 to 234 mm at f/4.6 to 5.7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d27 |
|---|---|---|---|---|---|
| 1 | 61.6 | 4.6 | -2.254 | 21.082 | 42.279 |
| 2 | 154 | 5 | 44.173 | 10.462 | 42.27925 |
| 3 | 234 | 5.7 | 54.761 | 1.262 | 42.27336 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.425 | 2.064 | 1.80518 / 25.43 | element 1 |
| 2 | 71.954 | 6.191 | 1.60311 / 60.68 | element 2 |
| 3 | -392.957 | 0.079 | air |  |
| 4 | 88.647 | 3.175 | 1.49831 / 65.03 | element 3 |
| 5 | 1042.916 | 3.175 | air |  |
| 6 | infinity | d6 | air |  |
| 7 | -1559.892 | 2.381 | 1.76182 / 26.55 | element 4 |
| 8 | -42.91 | 1.191 | 1.834 / 37.17 | element 5 |
| 9 | 39.045 | 2.246 | air |  |
| 10 | -35.06 | 1.191 | 1.7725 / 49.6 | element 6 |
| 11 | 27.813 | 2.381 | 1.84666 / 23.89 | element 7 |
| 12 | -803.368 | 1.254 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 61.199 | 3.969 | 1.5168 / 64.2 | element 8 |
| 15 | -36.132 | 0.079 | air |  |
| 16 | 36.148 | 5.239 | 1.48749 / 70.21 | element 9 |
| 17 | -27.226 | 1.572 | 1.8061 / 40.94 | element 10 |
| 18 | 68.12 | 0.079 | air |  |
| 19 | 20.003 | 2.318 | 1.76182 / 26.55 | element 11 |
| 20 | 16.923 | 4.199 | 1.51633 / 64.15 | element 12 |
| 21 | 106.133 | 21.241 | air |  |
| 22 | -75.629 | 2.802 | 1.56732 / 42.82 | element 13 |
| 23 | -34.616 | 2.215 | air |  |
| 24 | -13.74 | 0.873 | 1.7725 / 49.6 | element 14 |
| 25 | -29.099 | 6.723 | air |  |
| 26 | 101.99 | 3 | 1.78472 / 25.75 | element 15 |
| 27 | 3859.961 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.6 | mm | 0.246 | printed | Embodiment 3 (table 3) in text.md |
| f_2 | focal length | position 2 | 154 | mm | 0.616 | printed | Embodiment 3 (table 3) in text.md |
| f_3 | focal length | position 3 | 234 | mm | 0.936 | printed | Embodiment 3 (table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -31.132 for the radius of surface 15. It is -36.132: with it all three focal
  lengths follow to 4 digits and the light is sharp. As printed they are 25 % short.
- Surface 6 is the light shielding plate S. It moves with the first group, and the space behind it
  is negative at the shortest focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
