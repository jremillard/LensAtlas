# Zoom lens, 10 elements, 39 to 62 mm, f/3.5

- lens: US4701033A/embodiment-8
- source: US4701033A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 62
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Variable focal length lens system".
It has 10 elements with spherical surfaces only. The focal length is 39 to 62 mm at f/3.5. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 3.5 | not given | 2 | 6.743 | 12.557 | 10.914171 |
| 2 | 62 | 3.5 | not given | 17.284 | 2.243 | 3.028 | 24.944486 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.389 | 1.5 | 1.84666 / 23.88 | element 1 |
| 2 | 36.269 | 3.3 | 1.7545 / 51.57 | element 2 |
| 3 | 92.027 | 0.15 | air |  |
| 4 | 21.276 | 3.2 | 1.6968 / 56.47 | element 3 |
| 5 | 36.442 | d5 | air |  |
| 6 | -71.032 | 1.1 | 1.6968 / 56.47 | element 4 |
| 7 | 26.695 | 1.7 | 1.84666 / 23.83 | element 5 |
| 8 | 81.505 | d8 | air |  |
| 9 | 26.757 | 2.2 | 1.7725 / 49.77 | element 6 |
| 10 | -28.036 | 0.55 | air |  |
| 11 | -15.975 | 0.8 | 1.75 / 25.14 | element 7 |
| 12 | 30.496 | 2.373 | air |  |
| 13 | 106.499 | 3.28 | 1.8075 / 35.45 | element 8 |
| 14 | -18.217 | d14 | air |  |
| 15 | -28.199 | 2 | 1.7725 / 49.77 | element 9 |
| 16 | -25.09 | 0.8 | air |  |
| 17 | -23.072 | 1.2 | 1.7725 / 49.77 | element 10 |
| 18 | -603.5 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 62 | mm | 0.248 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 3 is printed as 32.027 and taken as 92.027. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
