# Zoom lens, 15 elements, 81.4 to 195.1 mm, f/4

- lens: US4439017A/embodiment-2
- source: US4439017A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.4 to 195.1
- f_number: 4
- half_field_deg: 15 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 81.4 to 195.1 mm at f/4, with a half field of 15 to 6.25 degrees.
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
| 1 | 81.4 | 4 | 15 | 1.6 | 28.56 | 12 | 40.067185 |
| 2 | 125.4 | 4 | not given | 22.33 | 18.78 | 1.05 | 40.074337 |
| 3 | 195.1 | 4 | 6.25 | 36.2 | 3.14 | 2.82 | 40.057235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.88 | 2.64 | 1.68893 / 31.1 | element 1 |
| 2 | 65.45 | 6.8 | 1.497 / 81.6 | element 2 |
| 3 | -399.13 | 0.2 | air |  |
| 4 | 85.28 | 5 | 1.497 / 81.6 | element 3 |
| 5 | -1787.93 | d5 | air |  |
| 6 | 816.44 | 2.2 | 1.7725 / 49.6 | element 4 |
| 7 | 80.11 | 1.5 | air |  |
| 8 | -567.43 | 4.3 | 1.84666 / 23.9 | element 5 |
| 9 | -39.29 | 2 | 1.6968 / 55.5 | element 6 |
| 10 | 122.18 | 2.58 | air |  |
| 11 | -50.42 | 1.5 | 1.6968 / 55.5 | element 7 |
| 12 | 234.59 | d12 | air |  |
| 13 | 142.09 | 6.05 | 1.618 / 63.4 | element 8 |
| 14 | -32.61 | 1.5 | 1.7552 / 27.5 | element 9 |
| 15 | -67.37 | d15 | air |  |
| 16 | 39.1 | 4.8 | 1.48749 / 70 | element 10 |
| 17 | 132.25 | 0.15 | air |  |
| 18 | 46.97 | 3.1 | 1.56873 / 63.1 | element 11 |
| 19 | 156.78 | 6.13 | air |  |
| 20 | -638.97 | 2 | 1.834 / 37.2 | element 12 |
| 21 | 104.99 | 37.56 | air |  |
| 22 | 178.5 | 2.6 | 1.60342 / 38 | element 13 |
| 23 | -123.05 | 5.87 | air |  |
| 24 | -24.02 | 1.5 | 1.7735 / 49.6 | element 14 |
| 25 | -111.39 | 0.15 | air |  |
| 26 | 66.12 | 3.5 | 1.60562 / 43.7 | element 15 |
| 27 | -221.28 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.4 | mm | 0.326 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 125.4 | mm | 0.502 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 195.1 | mm | 0.78 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 12.5 to 30 degrees for the lenses of this invention together.
