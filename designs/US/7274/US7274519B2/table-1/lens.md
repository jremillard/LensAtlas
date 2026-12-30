# Zoom lens, 12 elements, 52.43 to 194 mm, f/4.4 to 6.07

- lens: US7274519B2/table-1
- source: US7274519B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.43 to 194
- f_number: 4.4 to 6.07
- half_field_deg: 16.35 to 4.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 52.43 to 194 mm at f/4.4 to 6.07, with a half field of
16.35 to 4.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 52.43 | 4.4 | 16.35 | 1.5 | 24.2 | 40.950675 |
| 2 | 134.9 | not given | not given | 32.1 | 7.7 | 52.76623 |
| 3 | 194 | 6.07 | 4.33 | 37.4 | 0.1 | 62.948482 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.02 | 1 | 1.834 / 37.2 | element 1 |
| 2 | 49.68 | 4.3 | 1.497 / 81.6 | element 2 |
| 3 | 5398.88 | 0.1 | air |  |
| 4 | 65.08 | 4.1 | 1.4875 / 70.2 | element 3 |
| 5 | -207.98 | d5 | air |  |
| 6 | -273.31 | 2.9 | 1.7552 / 27.5 | element 4 |
| 7 | -25.11 | 1 | 1.6204 / 60.3 | element 5 |
| 8 | 40.08 | 2.7 | air |  |
| 9 | -26.53 | 1 | 1.651 / 56.2 | element 6 |
| 10 | -1937.26 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 54.7 | 4.7 | 1.5163 / 64.2 | element 7 |
| 13 | -20.93 | 1 | 1.7552 / 27.5 | element 8 |
| 14 | -54.03 | 0.1 | air |  |
| 15 | 23.26 | 3.9 | 1.4875 / 70.2 | element 9 |
| 16 | 1935.87 | 20.8 | air |  |
| 17 | 52.21 | 1 | 1.651 / 56.2 | element 10 |
| 18 | 13.64 | 3.7 | 1.5814 / 40.8 | element 11 |
| 19 | -92.49 | 1.6 | air |  |
| 20 | -16.2 | 1.5 | 1.744 / 44.8 | element 12 |
| 21 | -41.82 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.43 | mm | 0.21 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 194.822). The
  patent means something else, or the number was misread.
