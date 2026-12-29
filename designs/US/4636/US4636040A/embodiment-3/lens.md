# Zoom lens, 14 elements, 35.9 to 102.7 mm, f/4.1

- lens: US4636040A/embodiment-3
- source: US4636040A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 102.7
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 35.9 to 102.7 mm at f/4.1. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9 | 4.1 | not given | 1 | 17.679 | 11.781 | 50.272632 |
| 2 | 70 | 4.1 | not given | 17.474 | 7.212 | 3.891 | 65.52777 |
| 3 | 102.7 | 4.1 | not given | 21.529 | 1.5 | 1 | 82.226346 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -421.934 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 95.238 | 6 | 1.691 / 54.75 | element 2 |
| 3 | -125.494 | 0.15 | air |  |
| 4 | 44.007 | 3.8 | 1.78831 / 47.32 | element 3 |
| 5 | 92.826 | d5 | air |  |
| 6 | 50.831 | 1.2 | 1.7545 / 51.57 | element 4 |
| 7 | 15.535 | 4.348 | air |  |
| 8 | -121.921 | 1.2 | 1.62135 / 61.28 | element 5 |
| 9 | 39.172 | 0.5 | air |  |
| 10 | 24.167 | 2.8 | 1.84666 / 23.88 | element 6 |
| 11 | 87.082 | 3 | air |  |
| 12 | -29.809 | 1.2 | 1.62135 / 61.28 | element 7 |
| 13 | -279.569 | d13 | air |  |
| 14 | 137.815 | 3.5 | 1.5168 / 64.12 | element 8 |
| 15 | -51.858 | 0.15 | air |  |
| 16 | 44.253 | 3.7 | 1.53241 / 51.54 | element 9 |
| 17 | -54.054 | 1.2 | 1.80518 / 25.43 | element 10 |
| 18 | 1432.541 | d18 | air |  |
| 19 | 25.986 | 4.15 | 1.60565 / 37.81 | element 11 |
| 20 | 177.655 | 5.116 | air |  |
| 21 | -69.722 | 4.6 | 1.80741 / 31.59 | element 12 |
| 22 | 29.064 | 2.8 | air |  |
| 23 | -466.446 | 3.431 | 1.51728 / 69.56 | element 13 |
| 24 | -27.993 | 0.2 | air |  |
| 25 | 41.201 | 5.721 | 1.51763 / 53.47 | element 14 |
| 26 | -470.241 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102.7 | mm | 0.411 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The numbers are those of claim 15, which repeats Embodiment 3 (Table 6). The claim prints 1.000
  for the thickness of surface 1; Table 6 prints 2.000, which also fits the printed sum of the
  thicknesses, 91.226.
