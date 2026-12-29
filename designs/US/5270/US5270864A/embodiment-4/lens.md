# Zoom lens, 5 elements, 199.9 to 189.9 mm, f/8

- lens: US5270864A/embodiment-4
- source: US5270864A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 199.9 to 189.9
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for use in copying
apparatus". It has 5 elements with spherical surfaces only. The focal length is 199.9 to 189.9 mm at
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
| 1 | 199.9 | 8 | not given | 3.5 | 4.4 | 174.472012 |
| 2 | 189.9 | 8 | not given | 11.27 | 12.18 | 157.944196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -123 | 4.5 | 1.67 / 39.2 | element 1 |
| 2 | -220 | d2 | air |  |
| 3 | 42.32 | 11.3 | 1.6968 / 55.4 | element 2 |
| 4 | 83.03 | 3.1 | air |  |
| 5 | -204.56 | 4.3 | 1.5955 / 39.2 | element 3 |
| 6 | 39.03 | 3.9 | air |  |
| 7 | 67.5 | 4.6 | 1.7495 / 50 | element 4 |
| 8 | -111.59 | d8 | air |  |
| 9 | 220 | 4.5 | 1.67 / 39.2 | element 5 |
| 10 | 123 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 199.9 | mm | 0.8 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 189.9 | mm | 0.76 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
