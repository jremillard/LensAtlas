# Zoom lens, 12 elements, 141 to 266.99 mm, f/4.2 to 4.5

- lens: US5227919A/example-3
- source: US5227919A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141 to 266.99
- f_number: 4.2 to 4.5
- half_field_deg: 21.3 to 11.6
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 141 to 266.99 mm at f/4.2 to 4.5, with a half field of 21.3 to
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d22 |
|---|---|---|---|---|---|---|
| 1 | 141 | 4.2 | 21.3 | 3.48 | 28.36 | 175.27738 |
| 2 | 202.29 | not given | not given | 31.23 | 15.68 | 178.251763 |
| 3 | 266.99 | 4.5 | 11.6 | 47.77 | 3 | 178.438095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.491 | 3.2 | 1.85501 / 23.9 | element 1 |
| 2 | 73.067 | 8.23 | 1.60548 / 60.7 | element 2 |
| 3 | -586.907 | 0.2 | air |  |
| 4 | 124.195 | 3.16 | 1.60548 / 60.7 | element 3 |
| 5 | 153.714 | d5 | air |  |
| 6 | -598.485 | 2.2 | 1.77621 / 49.6 | element 4 |
| 7 | 65.786 | 6.26 | air |  |
| 8 | -57.697 | 2.2 | 1.60548 / 60.7 | element 5 |
| 9 | 93.237 | 4.6 | 1.85501 / 23.9 | element 6 |
| 10 | -389.529 | d10 | air |  |
| 11 | 276.232 | 4.28 | 1.60548 / 60.7 | element 7 |
| 12 | -138.926 | 0.2 | air |  |
| 13 | 91.269 | 4.63 | 1.71615 / 53.8 | element 8 |
| 14 | -888.411 | 1.69 | air |  |
| 15 | -131.983 | 2.5 | 1.73429 / 28.5 | element 9 |
| 16 | -390.509 | 20 | air |  |
| 17 | -544.918 | 2.5 | 1.76859 / 26.5 | element 10 |
| 18 | 105.061 | 2.94 | air |  |
| 19 | 3622.722 | 4 | 1.69979 / 55.5 | element 11 |
| 20 | -135.322 | 0.2 | air |  |
| 21 | 837.878 | 4.14 | 1.69979 / 55.5 | element 12 |
| 22 | -157.598 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141 | mm | 0.564 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 202.29 | mm | 0.809 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 266.99 | mm | 1.07 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 265.471). The
  patent means something else, or the number was misread.
- Index: the patent does not say for which light it is. All 7 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.60548 is the glass with 1.60311 at the
  d line.
