# Zoom lens, 4 elements, 40 to 60 mm, f/5.6

- lens: US4815830A/example-1
- source: US4815830A
- example: Example 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 5.6
- half_field_deg: 28.4 to 19.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small sized zoom lens". It has 4 elements
with spherical surfaces only. The focal length is 40 to 60 mm at f/5.6, with a half field of 28.4 to
19.85 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 40 | 5.6 | 28.4 | 27.5 | 8.039832 |
| 2 | 60 | 5.6 | 19.85 | 7.9 | 46.450334 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.64 | 2.18 | 1.78472 / 25.7 | element 1 |
| 2 | 235.87 | 1.34 | air |  |
| 3 | -29.3 | 1 | 1.84666 / 23.9 | element 2 |
| 4 | 22.88 | 5.43 | air |  |
| 5 | 59.67 | 1.65 | 1.6968 / 55.5 | element 3 |
| 6 | -19.04 | d6 | air |  |
| 7 | -21.71 | 1.34 | 1.60311 / 60.7 | element 4 |
| 8 | -47.86 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
