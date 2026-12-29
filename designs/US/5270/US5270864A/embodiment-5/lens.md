# Zoom lens, 5 elements, 199.9 to 190 mm, f/8

- lens: US5270864A/embodiment-5
- source: US5270864A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 199.9 to 190
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use in copying
apparatus". It has 5 elements with spherical surfaces only. The focal length is 199.9 to 190 mm at
f/8. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 199.9 | 8 | not given | 1 | 5.2 | 175.931224 |
| 2 | 190 | 8 | not given | 5.31 | 9.5 | 162.767016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -108 | 4 | 1.717 / 47.9 | element 1 |
| 2 | -239.6 | d2 | air |  |
| 3 | 39.83 | 7.9 | 1.7545 / 51.6 | element 2 |
| 4 | 109.2 | 2.2 | air |  |
| 5 | -540.76 | 3 | 1.6129 / 37 | element 3 |
| 6 | 35.36 | 5.4 | air |  |
| 7 | 75.54 | 6.2 | 1.7725 / 49.8 | element 4 |
| 8 | -120.02 | d8 | air |  |
| 9 | 239.6 | 4 | 1.717 / 47.9 | element 5 |
| 10 | 108 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 199.9 | mm | 0.8 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 190 | mm | 0.76 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
