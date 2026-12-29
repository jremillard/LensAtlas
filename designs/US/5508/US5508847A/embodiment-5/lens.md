# Zoom lens, 13 elements, 102.5 to 292 mm, f/4.56 to 6

- lens: US5508847A/embodiment-5
- source: US5508847A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.5 to 292
- f_number: 4.56 to 6
- half_field_deg: 11.6 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens for 35 mm photos". It has 13
elements with spherical surfaces only. The focal length is 102.5 to 292 mm at f/4.56 to 6, with a
half field of 11.6 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 102.5004 | 4.56 | 11.6 | 2.4471 | 20.5138 | 25.7976 | 27.7352 | 35.97208 |
| 2 | 200 | not given | not given | 29.818 | 24.8355 | 9.6483 | 12.1918 | 64.77676 |
| 3 | 292 | 6 | 4.1 | 46.0605 | 27.4001 | 3.0073 | 0.0258 | 81.86935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.667 | 2 | 1.80218 / 44.7 | element 1 |
| 2 | 63.76 | 7.5 | 1.49782 / 82.6 | element 2 |
| 3 | -394.822 | 0.2 | air |  |
| 4 | 60.429 | 7.2 | 1.49782 / 82.6 | element 3 |
| 5 | 751.098 | d5 | air |  |
| 6 | 78.889 | 2 | 1.75692 / 31.6 | element 4 |
| 7 | 20.093 | 0.5 | air |  |
| 8 | 20.338 | 3.6 | 1.80458 / 25.5 | element 5 |
| 9 | 41.659 | d9 | air |  |
| 10 | -25.133 | 2 | 1.77279 / 49.4 | element 6 |
| 11 | -33.52 | 0.7 | air |  |
| 12 | -24.944 | 2.3 | 1.80458 / 25.5 | element 7 |
| 13 | -24.652 | d13 | air |  |
| 14 | 59.084 | 2.5 | 1.86074 / 23 | element 8 |
| 15 | 38.754 | 3 | air |  |
| 16 | -2587.516 | 4 | 1.5186 / 69.9 | element 9 |
| 17 | -84.303 | 0.5 | air |  |
| 18 | 44.573 | 4.8 | 1.56384 / 60.7 | element 10 |
| 19 | -36.479 | 0.5 | air |  |
| 20 | -33.32 | 1.5 | 1.6727 / 32.2 | element 11 |
| 21 | -48.198 | d21 | air |  |
| 22 | -132.405 | 2.5 | 1.80458 / 25.5 | element 12 |
| 23 | -33.558 | 0.5 | air |  |
| 24 | -32.874 | 1.8 | 1.80411 / 46.5 | element 13 |
| 25 | 46.284 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5004 | mm | 0.41 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.9784 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.7898 | mm | 0.259 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.8871 | mm | 0.328 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text puts it in the fourth lens group, in front of its first lens It does not say at
  what distance, so surface 14 next to it is used.
