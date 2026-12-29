# Copying lens, 5 elements, 88.176 mm, f/7

- lens: US4735496A/example-6
- source: US4735496A
- example: Example 6, in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 88.176
- f_number: 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying zoom
lens system". It has 5 elements with spherical surfaces only. The focal length is 88.176 mm at f/7.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d2 | d8 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 88.176 | 7 | not given | 163.796962 | 2 | 2.222 | 163.367578 |
| 2 | not given | 7 | not given | 204.844284 | 4.753 | 5.28 | 116.511798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.953 | 2.465 | 1.80518 / 25.4 | element 1 |
| 2 | -74.129 | d2 | air |  |
| 3 | 17.14 | 5.43 | 1.804 / 46.6 | element 2 |
| 4 | 14.537 | 4.771 | air |  |
| 5 | 39.991 | 3.014 | 1.64 / 60.1 | element 3 |
| 6 | -39.991 | 4.771 | air |  |
| 7 | -14.537 | 5.43 | 1.8044 / 46.6 | element 4 |
| 8 | -17.14 | d8 | air |  |
| 9 | 74.129 | 2.465 | 1.80518 / 25.4 | element 5 |
| 10 | 42.953 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 88.176 | mm | 0.353 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Half viewing angles of the order of 20 to 30 degrees and magnifications from -1.25 to -0.6, for
  all examples.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the object distance nowhere. It says that the distance from object to image
  stays the same, and draws the lens at a magnification of -1. Position 1 is taken there, which
  gives 359.73 from object to image; for position 2 the object distance that gives the same length
  was calculated (magnification -0.6019, or 1.661 the other way round).
- Aperture: the patent does not say for which magnification the F-number holds.
