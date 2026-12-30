# Zoom projection lens, 9 elements, 55.65 to 106.85 mm, f/3.13 to 3.89

- lens: US5179473A/embodiment-4
- source: US5179473A
- example: Embodiment 4, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.65 to 106.85
- f_number: 3.13 to 3.89
- half_field_deg: 17.9 to 9.6
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 55.65 to 106.85 mm at f/3.13 to 3.89, with a half field
of 17.9 to 9.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d18 |
|---|---|---|---|---|---|
| 1 | 55.65 | 3.13 | 17.9 | 89.93 | 122.488148 |
| 2 | 83.47 | not given | not given | 36.4 | 148.773616 |
| 3 | 106.85 | 3.89 | 9.6 | 12.98 | 170.853259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.72 | 5.27 | 1.51825 / 64.1 | element 1 |
| 2 | 484.537 | 0.2 | air |  |
| 3 | 62.211 | 2 | 1.71615 / 53.8 | element 2 |
| 4 | 30.785 | 13.45 | air |  |
| 5 | -79.625 | 2 | 1.79012 / 44.2 | element 3 |
| 6 | 128.038 | 0.2 | air |  |
| 7 | 62.813 | 9 | 1.70443 / 30.1 | element 4 |
| 8 | -256.127 | d8 | air |  |
| 9 | 160.172 | 7.78 | 1.69979 / 55.5 | element 5 |
| 10 | -91.804 | 2.1 | air |  |
| 11 | -60.358 | 3 | 1.51825 / 64.1 | element 6 |
| 12 | -180.722 | 32.28 | air |  |
| 13 | -66.011 | 4 | 1.79191 / 25.7 | element 7 |
| 14 | 349.936 | 2.49 | air |  |
| 15 | -193.41 | 5.68 | 1.71615 / 53.8 | element 8 |
| 16 | -60.54 | 0.2 | air |  |
| 17 | 213.314 | 7.51 | 1.71615 / 53.8 | element 9 |
| 18 | -89.905 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.65 | mm | 0.223 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 83.47 | mm | 0.334 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 106.85 | mm | 0.427 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Index: the patent does not say for which light it is. All 6 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.51825 is the glass with 1.51633 at the
  d line.
