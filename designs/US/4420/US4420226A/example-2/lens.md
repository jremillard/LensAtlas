# Zoom lens, 14 elements, 100 to 300 mm, f/5.6

- lens: US4420226A/example-2
- source: US4420226A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of short total length". It has 14
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | not given | 5.3739 | 38.8614 | 27.2117 | 82.680424 |
| 2 | 200 | 5.6 | not given | 47.3739 | 19.8138 | 4.2593 | 82.680454 |
| 3 | 300 | 5.6 | not given | 61.3739 | 0.7662 | 9.3069 | 82.680531 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.1377 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 79.34557 | 7 | 1.58913 / 61.1 | element 2 |
| 3 | 1904.02193 | 0.2 | air |  |
| 4 | 109.96837 | 5 | 1.51633 / 64.1 | element 3 |
| 5 | 10912.13579 | d5 | air |  |
| 6 | -636.35662 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 50.81062 | 3.37554 | air |  |
| 8 | -58.74273 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 45.61285 | 3.59112 | 1.80518 / 25.4 | element 6 |
| 10 | 3405.77369 | d10 | air |  |
| 11 | 112.88949 | 5.46909 | 1.53172 / 48.9 | element 7 |
| 12 | -34.8569 | 2.4 | 1.80518 / 25.4 | element 8 |
| 13 | -64.13803 | d13 | air |  |
| 14 | 34.17055 | 4 | 1.51602 / 56.8 | element 9 |
| 15 | 91.21766 | 1 | air |  |
| 16 | 56.94571 | 2.5 | 1.80518 / 25.4 | element 10 |
| 17 | 28.62658 | 3.95989 | 1.5927 / 35.3 | element 11 |
| 18 | 71.95245 | 33.39907 | air |  |
| 19 | 148.09836 | 3.5 | 1.64 / 60.1 | element 12 |
| 20 | -115.55797 | 2.5229 | air |  |
| 21 | -30.00865 | 1.5 | 1.7725 / 49.6 | element 13 |
| 22 | 256.81878 | 3.85319 | 1.64769 / 33.8 | element 14 |
| 23 | -65.3886 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- l2 of the middle position is printed as 1.8138. The three spaces must add up to 71.447 as in the
  other positions, so it is 19.8138. With it the focal length of 200 comes out.
