# Zoom lens, 11 elements, 7.7 to 21.83 mm, f/2 to 4.5

- lens: US6414791B1/embodiment-4
- source: US6414791B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.7 to 21.83
- f_number: 2 to 4.5
- half_field_deg: 10.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for photographing a
stereoscopic image, zoom lens and image pickup optical system". It has 11 elements with spherical
surfaces only. The focal length is 7.7 to 21.83 mm at f/2 to 4.5, with a half field of 10.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d14 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.7 | 2 | 10.65 | 9.35 | 31.5 | 0.99 | 3.4 | 0.21 | 9.023549 |
| 2 | 13.44 | not given | not given | 6.22 | 14.51 | 14.35 | 0.96 | 9.42 | 9.014867 |
| 3 | 21.83 | 4.5 | not given | 3.85 | 1.69 | 14.02 | 1.79 | 24.11 | 9.032259 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -116.579 | 1.38 | 1.84666 / 23.8 | element 1 |
| 2 | -28.027 | 0.2 | air |  |
| 3 | -60.228 | 0.6 | 1.883 / 40.8 | element 2 |
| 4 | 12.644 | 21.98 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -12.486 | 1.8 | 1.834 / 37.2 | element 3 |
| 7 | -10.437 | 0.7 | 1.48749 / 70.2 | element 4 |
| 8 | -18.016 | d8 | air |  |
| 9 | -15.679 | 1.2 | 1.60311 / 60.6 | element 5 |
| 10 | -20.665 | 0.2 | air |  |
| 11 | -136.241 | 3.87 | 1.497 / 81.5 | element 6 |
| 12 | -28.238 | 0.19 | air |  |
| 13 | 33.85 | 4.9 | 1.497 / 81.5 | element 7 |
| 14 | -132.071 | d14 | air |  |
| 15 | 26.649 | 5.53 | 1.497 / 81.5 | element 8 |
| 16 | -137.451 | d16 | air |  |
| 17 | -1782.021 | 1 | 1.834 / 37.2 | element 9 |
| 18 | 12.527 | 6.98 | 1.60311 / 60.6 | element 10 |
| 19 | -52.765 | 1.09 | air |  |
| 20 | -22.961 | 1 | 1.8061 / 40.9 | element 11 |
| 21 | -32.848 | d21 | air |  |
| 22 | infinity | 25.4 | 1.58913 / 61.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.7 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 13.44 | mm | 0.0538 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 21.83 | mm | 0.0873 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
