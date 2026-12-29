# Reproduction lens, 7 elements, 39.149 to 40.721 mm, f/4

- lens: US4974948A/table-1
- source: US4974948A
- example: Table 1, in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 39.149 to 40.721
- f_number: 4
- half_field_deg: not given
- magnification: -0.112 to -0.1686
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for
varying magification". It has 7 elements with spherical surfaces only. The focal length is 39.149 to
40.721 mm at f/4. It is used at a magnification of -0.112 to -0.1686. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.149 | 4 | not given | 370.37 | 2.05 | 19.52138 |
| 2 | 39.916 | 4 | not given | 314.95 | 4.92 | 18.23623 |
| 3 | 40.721 | 4 | not given | 261.77 | 7.81 | 17.26816 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.28 | 3.29 | 1.8044 / 39.6 | element 1 |
| 2 | 52.26 | 0.1 | air |  |
| 3 | 13.14 | 4.7 | 1.79952 / 42.2 | element 2 |
| 4 | 39.37 | 1.1 | 1.80518 / 25.4 | element 3 |
| 5 | 8.69 | 11.14 | air |  |
| 6 | -9.41 | 1.7 | 1.80518 / 25.4 | element 4 |
| 7 | -13.36 | 0.2 | air |  |
| 8 | -44.38 | 3.52 | 1.6968 / 55.5 | element 5 |
| 9 | -14.9 | 0.1 | air |  |
| 10 | 41.2 | 4 | 1.6968 / 55.5 | element 6 |
| 11 | 42.56 | d11 | air |  |
| 12 | -391.39 | 2.5 | 1.713 / 53.9 | element 7 |
| 13 | -76.59 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.149 | mm | 0.157 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 39.916 | mm | 0.16 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 40.721 | mm | 0.163 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances are printed (lA). The magnifications and the last thickness are calculated
  from them, and the patent prints 0.112, 0.168 and 0.224.
