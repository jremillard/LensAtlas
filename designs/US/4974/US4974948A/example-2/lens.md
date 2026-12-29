# Reproduction lens, 4 elements, 29.905 to 30.098 mm, f/5

- lens: US4974948A/example-2
- source: US4974948A
- example: Example 2, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 29.905 to 30.098
- f_number: 5
- half_field_deg: not given
- magnification: -0.112 to -0.224
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for
varying magification". It has 4 elements with spherical surfaces only. The focal length is 29.905 to
30.098 mm at f/5. It is used at a magnification of -0.112 to -0.224. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 29.905 | 5 | not given | 295.92 | 1.12 | 25.01237 |
| 2 | 30.001 | 5 | not given | 207.49 | 2.96 | 25.01642 |
| 3 | 30.098 | 5 | not given | 163.27 | 4.81 | 25.01149 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.37 | 4.77 | 1.804 / 46.6 | element 1 |
| 2 | 20.03 | 0.61 | air |  |
| 3 | -25.15 | 0.7 | 1.74077 / 27.8 | element 2 |
| 4 | 11.33 | 1.26 | air |  |
| 5 | 30.43 | 1.83 | 1.83481 / 42.7 | element 3 |
| 6 | -18.07 | d6 | air |  |
| 7 | 161.87 | 1.8 | 1.7725 / 49.6 | element 4 |
| 8 | 259.34 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.905 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 30.001 | mm | 0.12 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 30.098 | mm | 0.12 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances are printed (lA). The magnifications and the last thickness are calculated
  from them, and the patent prints 0.112, 0.168 and 0.224.
