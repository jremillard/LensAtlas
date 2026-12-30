# Zoom projection lens, 7 elements, 65.02 to 130.06 mm, f/4.05 to 5.59

- lens: US5179473A/embodiment-5
- source: US5179473A
- example: Embodiment 5, in text.md
- type: zoom projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 65.02 to 130.06
- f_number: 4.05 to 5.59
- half_field_deg: 15.5 to 7.9
- wavelength_um: 0.5461
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 65.02 to 130.06 mm at f/4.05 to 5.59, with a half field
of 15.5 to 7.9 degrees. The table gives 3 positions.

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
| 1 | 65.02 | 4.05 | 15.5 | 61.7 | 130.059129 |
| 2 | 97.54 | not given | not given | 20.44 | 155.712083 |
| 3 | 130.06 | 5.59 | 7.9 | -0.19 | 181.362867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.514 | 2.4 | 1.71615 / 53.8 | element 1 |
| 2 | 30.056 | 10.5 | air |  |
| 3 | -76.715 | 2 | 1.72341 / 50.3 | element 2 |
| 4 | 88.606 | 0.5 | air |  |
| 5 | 56.527 | 4.47 | 1.70443 / 30.1 | element 3 |
| 6 | -206.284 | d6 | air |  |
| 7 | 65.024 | 6.8 | 1.69979 / 55.5 | element 4 |
| 8 | -608.465 | 3.78 | air |  |
| 9 | -45.59 | 16.51 | 1.76859 / 26.5 | element 5 |
| 10 | 190.642 | 1.64 | air |  |
| 11 | -249.375 | 6.72 | 1.72341 / 50.3 | element 6 |
| 12 | -51.727 | 0.15 | air |  |
| 13 | -5091.715 | 3.57 | 1.71615 / 53.8 | element 7 |
| 14 | -79.922 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 65.02 | mm | 0.26 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 97.54 | mm | 0.39 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 130.06 | mm | 0.52 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table of spaces prints 65.03 for the first focal length.
- The patent prints a negative space, -0.19, at position 3. It gives the printed focal length, but
  two lenses would overlap there, so this position cannot be built.
- Index: the patent does not say for which light it is. All 5 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.69979 is the glass with 1.69680 at the
  d line.
