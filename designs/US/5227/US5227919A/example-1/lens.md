# Zoom lens, 11 elements, 137.02 to 259.9 mm, f/4.6

- lens: US5227919A/example-1
- source: US5227919A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 137.02 to 259.9
- f_number: 4.6
- half_field_deg: 21.8 to 11.9
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 137.02 to 259.9 mm at f/4.6, with a half field of 21.8 to 11.9
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 137.02 | 4.6 | 21.8 | 4.17 | 41.64 | 185.861488 |
| 2 | 187.76 | not given | not given | 14.48 | 24.16 | 193.027963 |
| 3 | 259.9 | 4.6 | 11.9 | 21.36 | 2.97 | 207.301441 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.25 | 3.4 | 1.81265 / 25.4 | element 1 |
| 2 | 86.361 | 10.25 | 1.51825 / 64.1 | element 2 |
| 3 | -195.381 | 0.2 | air |  |
| 4 | 78.888 | 6.5 | 1.51825 / 64.1 | element 3 |
| 5 | 692.328 | d5 | air |  |
| 6 | 752.975 | 2.2 | 1.71615 / 53.8 | element 4 |
| 7 | 59.192 | 6.43 | air |  |
| 8 | -69.334 | 2.2 | 1.79012 / 44.2 | element 5 |
| 9 | 45.686 | 6.6 | 1.85501 / 23.9 | element 6 |
| 10 | 78144.312 | d10 | air |  |
| 11 | 123.329 | 3.25 | 1.69979 / 55.5 | element 7 |
| 12 | 609.155 | 0.2 | air |  |
| 13 | 66.276 | 4.15 | 1.71615 / 53.8 | element 8 |
| 14 | 176.08 | 12.1 | air |  |
| 15 | -96.387 | 12 | 1.73429 / 28.5 | element 9 |
| 16 | 96.389 | 2.77 | air |  |
| 17 | -1095.148 | 6.7 | 1.71615 / 53.8 | element 10 |
| 18 | -95.311 | 0.2 | air |  |
| 19 | 279.687 | 4.75 | 1.71615 / 53.8 | element 11 |
| 20 | -124.272 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 137.02 | mm | 0.548 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 187.76 | mm | 0.751 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 259.9 | mm | 1.04 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. All 7 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.51825 is the glass with 1.51633 at the
  d line.
