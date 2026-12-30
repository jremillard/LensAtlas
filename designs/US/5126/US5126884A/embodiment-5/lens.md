# Zoom lens, 11 elements, 30.796 to 78.43 mm

- lens: US5126884A/embodiment-5
- source: US5126884A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.796 to 78.43
- f_number: not given
- half_field_deg: 34.45 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 30.796 to 78.43 mm, with a half field of 34.45 to
15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 30.7958 | not given | 34.45 | 9.9437 | 8.820329 |
| 2 | 50.082 | not given | not given | 4.6937 | 28.127342 |
| 3 | 78.4299 | not given | 15.4 | 1.6637 | 56.50738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.83 | 1.5 | 1.84042 / 43.3 | element 1 |
| 2 | 12.568 | 2.8 | air |  |
| 3 | 17.853 | 4.8 | 1.65128 / 38.2 | element 2 |
| 4 | -87.166 | 2.5 | air |  |
| 5 | -18.522 | 4.2 | 1.79631 / 40.9 | element 3 |
| 6 | -24.442 | 1.3 | air |  |
| 7 | 75.646 | 1 | 1.79631 / 40.9 | element 4 |
| 8 | 12.252 | 5.2 | 1.58267 / 46.4 | element 5 |
| 9 | -54.987 | 1.2 | air |  |
| 10 | 99.504 | 4.6 | 1.50137 / 56.4 | element 6 |
| 11 | -8.938 | 2 | 1.80518 / 25.3 | element 7 |
| 12 | -13.341 | 2.49 | air |  |
| 13 | -83.756 | 1.2 | 1.62536 / 35.6 | element 8 |
| 14 | -45.843 | d14 | air |  |
| 15 | -56.714 | 2.8 | 1.72342 / 37.9 | element 9 |
| 16 | -17.838 | 1.9 | air |  |
| 17 | -18.646 | 1.2 | 1.86994 / 39.8 | element 10 |
| 18 | -176.125 | 4 | air |  |
| 19 | -12.175 | 1.3 | 1.59319 / 67.9 | element 11 |
| 20 | -50.151 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.7958 | mm | 0.123 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.8187 | mm | 0.0353 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50.082 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.1235 | mm | 0.112 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 78.4299 | mm | 0.314 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.4987 | mm | 0.226 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 13 is printed as -13.756 and taken as -83.756. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Stop: the text puts it between surfaces 12 and 13, but does not print the distance.
