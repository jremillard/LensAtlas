# Zoom lens, 15 elements, 29 to 101.5 mm, f/4.1 to 5.75

- lens: US6462885B2/embodiment-3
- source: US6462885B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.5
- f_number: 4.1 to 5.75
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 15 elements with spherical surfaces only. The focal length is 29 to 101.5 mm at
f/4.1 to 5.75, with a half field of 36.75 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 36.75 | 1.8 | 20.13 | 14.01 | 39.000919 |
| 2 | 54 | not given | not given | 15.36 | 8.98 | 10.76 | 55.171689 |
| 3 | 101.5 | 5.75 | 12.05 | 29.97 | 1.29 | 9.85 | 71.273238 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.446 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 65.548 | 8 | 1.603112 / 60.6 | element 2 |
| 3 | -1920.275 | 0.15 | air |  |
| 4 | 41.278 | 5 | 1.733997 / 51.5 | element 3 |
| 5 | 69.266 | d5 | air |  |
| 6 | 26.753 | 1.2 | 1.834807 / 42.7 | element 4 |
| 7 | 12.779 | 6.97 | air |  |
| 8 | -111.739 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 27.679 | 0.2 | air |  |
| 10 | 20.183 | 4.2 | 1.84666 / 23.8 | element 6 |
| 11 | -229.709 | 1.2 | air |  |
| 12 | -34.939 | 1 | 1.804 / 46.6 | element 7 |
| 13 | 343.16 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 382.311 | 0.9 | 1.805181 / 25.4 | element 8 |
| 16 | 13.917 | 3.2 | 1.6393 / 44.9 | element 9 |
| 17 | -70.454 | 0.2 | air |  |
| 18 | 26.018 | 2.5 | 1.72 / 43.7 | element 10 |
| 19 | -51.1 | 1.5 | air |  |
| 20 | -45.633 | 2.4 | 1.84666 / 23.8 | element 11 |
| 21 | -15.099 | 0.9 | 1.749497 / 35.3 | element 12 |
| 22 | 225.399 | d22 | air |  |
| 23 | -25.512 | 3 | 1.48749 / 70.2 | element 13 |
| 24 | -17.904 | 0.2 | air |  |
| 25 | 65.171 | 4 | 1.48749 / 70.2 | element 14 |
| 26 | -43.8 | 3.14 | air |  |
| 27 | -18.241 | 1.4 | 1.84666 / 23.8 | element 15 |
| 28 | -31.177 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
