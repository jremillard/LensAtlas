# Zoom lens, 15 elements, 81.4 to 195 mm, f/4

- lens: US4439017A/embodiment-3
- source: US4439017A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.4 to 195
- f_number: 4
- half_field_deg: 15 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 81.4 to 195 mm at f/4, with a half field of 15 to 6.25 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 81.4 | 4 | 15 | 1.54 | 22.65 | 15 | 37.562313 |
| 2 | 127.4 | 4 | not given | 22.27 | 14.25 | 2.67 | 37.548812 |
| 3 | 195 | 4 | 6.25 | 35.34 | 1.61 | 2.24 | 37.538803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.9 | 2.5 | 1.68893 / 31.1 | element 1 |
| 2 | 59 | 7 | 1.497 / 81.6 | element 2 |
| 3 | -422.96 | 0.1 | air |  |
| 4 | 84.54 | 4.8 | 1.48749 / 70.1 | element 3 |
| 5 | -786.42 | d5 | air |  |
| 6 | -278.4 | 2 | 1.713 / 53.8 | element 4 |
| 7 | 72.04 | 1.82 | air |  |
| 8 | -243.18 | 3.9 | 1.80518 / 25.4 | element 5 |
| 9 | -31.11 | 1.5 | 1.6968 / 55.5 | element 6 |
| 10 | 195.65 | 2.35 | air |  |
| 11 | -54.57 | 1.36 | 1.6968 / 55.5 | element 7 |
| 12 | 249.92 | d12 | air |  |
| 13 | 150.69 | 5.9 | 1.618 / 63.4 | element 8 |
| 14 | -31.34 | 1.5 | 1.7552 / 27.5 | element 9 |
| 15 | -59.25 | d15 | air |  |
| 16 | 37.91 | 3.82 | 1.497 / 81.6 | element 10 |
| 17 | 181.54 | 0.1 | air |  |
| 18 | 44.34 | 4.32 | 1.56873 / 63.1 | element 11 |
| 19 | 118.75 | 6.68 | air |  |
| 20 | -283.55 | 1.5 | 1.834 / 37.2 | element 12 |
| 21 | 111.9 | 39.18 | air |  |
| 22 | 95.61 | 2.31 | 1.60342 / 38 | element 13 |
| 23 | -2764.08 | 4.93 | air |  |
| 24 | -22.43 | 1.5 | 1.7725 / 49.6 | element 14 |
| 25 | -102.51 | 0.1 | air |  |
| 26 | 78.11 | 4.53 | 1.60562 / 43.7 | element 15 |
| 27 | -79.18 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.4 | mm | 0.326 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 127.4 | mm | 0.51 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 12.5 to 30 degrees for the lenses of this invention together.
