# Zoom lens, 5 elements, 40 to 60 mm, f/5.6

- lens: US4659186A/example-4
- source: US4659186A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 5.6
- half_field_deg: 28.4 to 19.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small size zoom lens". It has 5 elements with
spherical surfaces only. The focal length is 40 to 60 mm at f/5.6, with a half field of 28.4 to
19.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 40 | 5.6 | 28.4 | 21.2 | 2.723573 |
| 2 | 50 | 5.6 | not given | 15.2 | 16.077625 |
| 3 | 60 | 5.6 | 19.85 | 11.2 | 29.440642 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.56 | 3.22 | 1.755 / 52.3 | element 1 |
| 2 | -334.58 | 0.86 | air |  |
| 3 | -28.34 | 5 | 1.7495 / 35.3 | element 2 |
| 4 | 22.66 | 3.21 | air |  |
| 5 | 39.21 | 2.1 | 1.6968 / 55.5 | element 3 |
| 6 | -20.37 | d6 | air |  |
| 7 | -15.53 | 1 | 1.7725 / 49.6 | element 4 |
| 8 | -424.7 | 0.43 | air |  |
| 9 | -140.28 | 6.78 | 1.64328 / 47.9 | element 5 |
| 10 | -29.44 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
