# Zoom lens, 10 elements, 28.98 to 77.3 mm, f/3.45 to 5.88

- lens: US5899585A/example-4
- source: US5899585A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.98 to 77.3
- f_number: 3.45 to 5.88
- half_field_deg: 36.74 to 15.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact wide-angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 28.98 to 77.3 mm at f/3.45 to 5.88, with
a half field of 36.74 to 15.63 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 28.98 | 3.45 | 36.745 | 33.68 | 3.26 | 37.729205 |
| 2 | 50 | not given | not given | 11.92 | 18.14 | 37.716728 |
| 3 | 77.3 | 5.88 | 15.635 | 1.33 | 37.46 | 37.679139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.149 | 2.84 | 1.58913 / 61.2 | element 1 |
| 2 | 231.012 | 0.15 | air |  |
| 3 | 48.7 | 1.5 | 1.70154 / 41.2 | element 2 |
| 4 | 17.487 | 10.45 | air |  |
| 5 | -71.531 | 1.3 | 1.6296 / 57.4 | element 3 |
| 6 | 44.903 | 0 | air |  |
| 7 | 29.443 | 4.29 | 1.74753 / 27.7 | element 4 |
| 8 | 147.99 | d8 | air |  |
| 9 | 30.165 | 2.93 | 1.63754 / 55.6 | element 5 |
| 10 | -112.228 | 1.05 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 21.225 | 2.48 | 1.63258 / 56.7 | element 6 |
| 13 | 70.613 | 0.96 | air |  |
| 14 | -129.15 | 7.89 | 1.74217 / 27.7 | element 7 |
| 15 | 16.579 | 1.13 | air |  |
| 16 | 43.86 | 2.38 | 1.56771 / 42.4 | element 8 |
| 17 | -38.611 | d17 | air |  |
| 18 | -46.91 | 1.3 | 1.66533 / 51.3 | element 9 |
| 19 | 91.756 | 1.2 | air |  |
| 20 | 412.132 | 3.46 | 1.65268 / 50.8 | element 10 |
| 21 | -36.343 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.98 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 77.3 | mm | 0.309 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints the radius of surface 4 as 17.387. With it the image moves by 1.1 mm
  during the zoom and the longest focal length is 78.09 mm. With 17.487 the image stays in place and
  the focal lengths are right, as in the examples 2 and 3, so 17.487 is used.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.