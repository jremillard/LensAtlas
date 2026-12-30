# Zoom lens, 11 elements, 141.02 to 266.97 mm, f/4 to 4.4

- lens: US5227919A/example-5
- source: US5227919A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141.02 to 266.97
- f_number: 4 to 4.4
- half_field_deg: 21.3 to 11.6
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 141.02 to 266.97 mm at f/4 to 4.4, with a half field of 21.3 to
11.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 141.02 | 4 | 21.3 | 3.72 | 52.15 | 23.55 | 174.20761 |
| 2 | 192.92 | not given | not given | 23.82 | 30.6 | 17.66 | 181.54322 |
| 3 | 266.97 | 4.4 | 11.6 | 34.65 | 4.33 | 15.16 | 199.484588 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.435 | 3.5 | 1.85501 / 23.9 | element 1 |
| 2 | 56.405 | 10.86 | 1.70557 / 41.2 | element 2 |
| 3 | -734.742 | d3 | air |  |
| 4 | -561.285 | 3 | 1.71615 / 53.8 | element 3 |
| 5 | 86.484 | 6.71 | air |  |
| 6 | -91.722 | 2.5 | 1.51825 / 64.1 | element 4 |
| 7 | 82.446 | 4.19 | 1.85501 / 23.9 | element 5 |
| 8 | 265.052 | d8 | air |  |
| 9 | 172.008 | 5.13 | 1.69979 / 55.5 | element 6 |
| 10 | -189.836 | 0.2 | air |  |
| 11 | 135.748 | 4.1 | 1.69979 / 55.5 | element 7 |
| 12 | -1798.821 | 2.32 | air |  |
| 13 | -115.436 | 2.5 | 1.70443 / 30.1 | element 8 |
| 14 | -981.089 | d14 | air |  |
| 15 | 749.469 | 2.5 | 1.79191 / 25.7 | element 9 |
| 16 | 134.162 | 3.34 | air |  |
| 17 | -345.926 | 4.13 | 1.69979 / 55.5 | element 10 |
| 18 | -104.723 | 0.2 | air |  |
| 19 | -370.671 | 3.44 | 1.69979 / 55.5 | element 11 |
| 20 | -144.238 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141.02 | mm | 0.564 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 192.92 | mm | 0.772 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 266.97 | mm | 1.07 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. All 7 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.51825 is the glass with 1.51633 at the
  d line.
