# Zoom projection lens, 7 elements, 67.38 to 121.29 mm, f/4.04 to 5.08

- lens: US5179473A/embodiment-1
- source: US5179473A
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67.38 to 121.29
- f_number: 4.04 to 5.08
- half_field_deg: 15 to 8.4
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 67.38 to 121.29 mm at f/4.04 to 5.08, with a half field
of 15 to 8.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 67.38 | 4.04 | 15 | 51.38 | 123.034834 |
| 2 | 94.34 | not given | not given | 18.79 | 147.176065 |
| 3 | 121.29 | 5.08 | 8.4 | 0.69 | 171.306297 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.879 | 2.4 | 1.71615 / 53.8 | element 1 |
| 2 | 29.878 | 11.04 | air |  |
| 3 | -79.012 | 2 | 1.72341 / 50.3 | element 2 |
| 4 | 98.533 | 0.5 | air |  |
| 5 | 57.102 | 3.99 | 1.70443 / 30.1 | element 3 |
| 6 | -222.256 | d6 | air |  |
| 7 | 68.177 | 5.6 | 1.69979 / 55.5 | element 4 |
| 8 | 544.458 | 27.1 | air |  |
| 9 | -38.566 | 4.5 | 1.76859 / 26.5 | element 5 |
| 10 | 260.4 | 1.33 | air |  |
| 11 | -348.41 | 6.66 | 1.72341 / 50.3 | element 6 |
| 12 | -47.202 | 0.15 | air |  |
| 13 | 249.344 | 8.26 | 1.71615 / 53.8 | element 7 |
| 14 | -78.072 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.38 | mm | 0.27 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 94.34 | mm | 0.377 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 121.29 | mm | 0.485 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Index: the patent does not say for which light it is. All 5 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.69979 is the glass with 1.69680 at the
  d line.
