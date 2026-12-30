# Zoom lens, 10 elements, 141.01 to 266.99 mm, f/4.2 to 4.5

- lens: US5227919A/example-2
- source: US5227919A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141.01 to 266.99
- f_number: 4.2 to 4.5
- half_field_deg: 21.3 to 11.6
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 141.01 to 266.99 mm at f/4.2 to 4.5, with a half field of 21.3 to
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

| position | focal length | F-number | half field (deg) | d3 | d8 | d18 |
|---|---|---|---|---|---|---|
| 1 | 141.01 | 4.2 | 21.3 | 3.53 | 30.7 | 172.706689 |
| 2 | 201.79 | not given | not given | 31.39 | 16.84 | 176.872676 |
| 3 | 266.99 | 4.5 | 11.6 | 47.33 | 2.97 | 181.012542 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.178 | 3.5 | 1.81265 / 25.4 | element 1 |
| 2 | 60.235 | 8.86 | 1.71615 / 53.8 | element 2 |
| 3 | -6028.297 | d3 | air |  |
| 4 | 1232.586 | 2.5 | 1.77621 / 49.6 | element 3 |
| 5 | 64.385 | 6.93 | air |  |
| 6 | -54.053 | 2.5 | 1.60548 / 60.7 | element 4 |
| 7 | 120.665 | 4.36 | 1.85501 / 23.9 | element 5 |
| 8 | -290.544 | d8 | air |  |
| 9 | 131.491 | 4.64 | 1.60548 / 60.7 | element 6 |
| 10 | -241.619 | 0.2 | air |  |
| 11 | 114.097 | 4.11 | 1.71615 / 53.8 | element 7 |
| 12 | -1413.634 | 17.49 | air |  |
| 13 | -103.677 | 10.02 | 1.73429 / 28.5 | element 8 |
| 14 | 106.554 | 2.53 | air |  |
| 15 | 3002.135 | 4.15 | 1.69979 / 55.5 | element 9 |
| 16 | -120.317 | 0.2 | air |  |
| 17 | 386.058 | 4.66 | 1.69979 / 55.5 | element 10 |
| 18 | -147.29 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141.01 | mm | 0.564 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 201.79 | mm | 0.807 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 266.99 | mm | 1.07 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent does not say for which light it is. All 7 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.60548 is the glass with 1.60311 at the
  d line.
