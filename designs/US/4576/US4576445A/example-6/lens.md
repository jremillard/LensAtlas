# Zoom lens, 18 elements, 28.8 to 131 mm, f/4.14 to 4.65

- lens: US4576445A/example-6
- source: US4576445A
- example: Example 6 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 131
- f_number: 4.14 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 28.8 to 131 mm at f/4.14 to 4.65. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d12 | d15 | d30 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.14 | 0.252 | 15.067 | 14.827 | 40.283 |
| 2 | 61.423 | not given | 13.588 | 7.04 | 9.518 | 53.62 |
| 3 | 131 | 4.65 | 24.79 | 3.808 | 1.547 | 64.822 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.332 | 1.1 | 1.86074 / 23 | element 1 |
| 2 | 56.3 | 9.6 | 1.56384 / 60.8 | element 2 |
| 3 | -390 | 0.2 | air |  |
| 4 | 40 | 5.5 | 1.6968 / 55.6 | element 3 |
| 5 | 141.068 | d5 | air |  |
| 6 | 120.614 | 0.8 | 1.87739 / 38.1 | element 4 |
| 7 | 17.104 | 4.6 | air |  |
| 8 | 178.353 | 4.2 | 1.7847 / 26.1 | element 5 |
| 9 | -26.914 | 0.8 | 1.78797 / 47.5 | element 6 |
| 10 | 35.068 | 0 | air |  |
| 11 | 26.268 | 1.6 | 1.80518 / 25.4 | element 7 |
| 12 | 50.543 | d12 | air |  |
| 13 | -19.847 | 1 | 1.6516 / 58.5 | element 8 |
| 14 | 32.684 | 3.55 | 1.79631 / 41 | element 9 |
| 15 | -52.564 | d15 | air |  |
| 16 | 94.773 | 3.8 | 1.56883 / 56 | element 10 |
| 17 | -59.165 | 0.2 | air |  |
| 18 | 74.562 | 6.9 | 1.58913 / 61.2 | element 11 |
| 19 | -27.112 | 1 | 1.79504 / 28.6 | element 12 |
| 20 | -80.007 | 0.2 | air |  |
| 21 | 31.154 | 5.45 | 1.4645 / 65.8 | element 13 |
| 22 | -227.133 | 6.95 | air |  |
| 23 | -150.792 | 3.8 | 1.7495 / 35.2 | element 14 |
| 24 | -61.292 | 2.6 | 1.90265 / 35.8 | element 15 |
| 25 | 31.901 | 2.55 | air |  |
| 26 | 243.71 | 2.6 | 1.6223 / 53.1 | element 16 |
| 27 | -44.527 | 0.2 | air |  |
| 28 | 44.26 | 7.15 | 1.51118 / 50.9 | element 17 |
| 29 | -22.137 | 0.95 | 1.78797 / 47.5 | element 18 |
| 30 | -130.769 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.283 | mm | 0.1728 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 61.423 | mm | 0.246 | printed | Example 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 53.62 | mm | 0.368538 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.822 | mm | 0.786 | printed | Example 6 in text.md |
| f_g1 | focal length, surfaces 1 to 5 |  | 63.638 | mm | 0.2546 | printed | lens table of Example 6 in text.md |
| f_g2 | focal length, surfaces 6 to 12 |  | -20.297 | mm | 0.0812 | printed | lens table of Example 6 in text.md |
| f_g3 | focal length, surfaces 13 to 15 |  | -83.217 | mm | 0.3329 | printed | lens table of Example 6 in text.md |
| f_g4 | focal length, surfaces 16 to 30 |  | 30.445 | mm | 0.1218 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 26 is 243.71, the patent
  text has 234.71 (r25 there). With this number the printed focal lengths and back focuses follow at
  all positions.
- The patent calls surface 24 "r23'". From there on its surface numbers are one smaller than here.
- Stop: the text says only that it moves together with the third lens group.
- The table was read by an AI from the text of the patent and traced before it was taken.
