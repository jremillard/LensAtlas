# Zoom projection lens, 9 elements, 67.53 to 121.55 mm, f/3.13 to 4.08

- lens: US5179473A/embodiment-2
- source: US5179473A
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67.53 to 121.55
- f_number: 3.13 to 4.08
- half_field_deg: 14.9 to 8.4
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 67.53 to 121.55 mm at f/3.13 to 4.08, with a half field
of 14.9 to 8.4 degrees. The table gives 3 positions.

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
| 1 | 67.53 | 3.13 | 14.9 | 50.35 | 122.933459 |
| 2 | 94.54 | not given | not given | 18.33 | 145.382878 |
| 3 | 121.55 | 4.08 | 8.4 | 0.54 | 167.83245 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 305.877 | 3.2 | 1.51825 / 64.1 | element 1 |
| 2 | -305.877 | 0.15 | air |  |
| 3 | 46.808 | 2.4 | 1.71615 / 53.8 | element 2 |
| 4 | 29.83 | 11.9 | air |  |
| 5 | -59.391 | 2 | 1.72341 / 50.3 | element 3 |
| 6 | 104.139 | 0.5 | air |  |
| 7 | 63.525 | 4.3 | 1.70443 / 30.1 | element 4 |
| 8 | -347.662 | d8 | air |  |
| 9 | 164.553 | 4.4 | 1.69979 / 55.5 | element 5 |
| 10 | -93.213 | 1.87 | air |  |
| 11 | -48.941 | 2.2 | 1.51977 / 52.4 | element 6 |
| 12 | -96.441 | 23.1 | air |  |
| 13 | -57.136 | 4.5 | 1.76859 / 26.5 | element 7 |
| 14 | 242.797 | 1.54 | air |  |
| 15 | -399.533 | 5.15 | 1.72341 / 50.3 | element 8 |
| 16 | -60.255 | 0.15 | air |  |
| 17 | 302.634 | 7.4 | 1.71615 / 53.8 | element 9 |
| 18 | -69.357 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.53 | mm | 0.27 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 94.54 | mm | 0.378 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 121.55 | mm | 0.486 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Index: the patent does not say for which light it is. All 7 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.51825 is the glass with 1.51633 at the
  d line.
