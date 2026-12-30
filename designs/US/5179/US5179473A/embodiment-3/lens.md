# Zoom projection lens, 9 elements, 64.38 to 122.31 mm, f/3.13 to 4.02

- lens: US5179473A/embodiment-3
- source: US5179473A
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 64.38 to 122.31
- f_number: 3.13 to 4.02
- half_field_deg: 15.6 to 8.4
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 64.38 to 122.31 mm at f/3.13 to 4.02, with a half field
of 15.6 to 8.4 degrees. The table gives 3 positions.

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
| 1 | 64.38 | 3.13 | 15.6 | 69.27 | 122.785514 |
| 2 | 93.34 | not given | not given | 22.84 | 144.253156 |
| 3 | 122.31 | 4.02 | 8.4 | -1.6 | 165.724214 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.181 | 3.65 | 1.51825 / 64.1 | element 1 |
| 2 | 1675.586 | 0.15 | air |  |
| 3 | 53.831 | 2.4 | 1.71615 / 53.8 | element 2 |
| 4 | 31.903 | 13.38 | air |  |
| 5 | -75.273 | 2 | 1.72341 / 50.3 | element 3 |
| 6 | 97.047 | 0.15 | air |  |
| 7 | 61.114 | 5 | 1.70443 / 30.1 | element 4 |
| 8 | -484.365 | d8 | air |  |
| 9 | 141.192 | 4.5 | 1.69979 / 55.5 | element 5 |
| 10 | -99.292 | 1.44 | air |  |
| 11 | -56.75 | 5 | 1.51977 / 52.4 | element 6 |
| 12 | -155.115 | 21.35 | air |  |
| 13 | -53.441 | 5 | 1.76859 / 26.5 | element 7 |
| 14 | 256.296 | 1.46 | air |  |
| 15 | -393.012 | 8.45 | 1.72341 / 50.3 | element 8 |
| 16 | -59.587 | 0.15 | air |  |
| 17 | 310.345 | 6.85 | 1.71615 / 53.8 | element 9 |
| 18 | -74.5 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 64.38 | mm | 0.258 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 93.34 | mm | 0.373 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 122.31 | mm | 0.489 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints a negative space, -1.6, at position 3. It gives the printed focal length, but
  two lenses would overlap there, so this position cannot be built.
- Index: the patent does not say for which light it is. All 7 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.51825 is the glass with 1.51633 at the
  d line.
