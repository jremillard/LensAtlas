# Copying lens, 5 elements, 87.193 mm, f/8

- lens: US4735496A/example-4
- source: US4735496A
- example: Example 4, in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 87.193
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying zoom
lens system". It has 5 elements with spherical surfaces only. The focal length is 87.193 mm at f/8.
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
| 1 | 87.193 | 8 | not given | 162.768494 | 2 | 2.222 | 162.335117 |
| 2 | not given | 8 | not given | 203.201257 | 4.89 | 5.433 | 115.80417 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.963 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | -87.548 | d2 | air |  |
| 3 | 17.041 | 5.2 | 1.834 / 37.2 | element 2 |
| 4 | 14.499 | 3.853 | air |  |
| 5 | 38.985 | 3.113 | 1.62041 / 60.3 | element 3 |
| 6 | -38.985 | 3.853 | air |  |
| 7 | -14.499 | 5.2 | 1.834 / 37.2 | element 4 |
| 8 | -17.041 | d8 | air |  |
| 9 | 87.548 | 3 | 1.80518 / 25.4 | element 5 |
| 10 | 47.963 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 87.193 | mm | 0.349 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Half viewing angles of the order of 20 to 30 degrees and magnifications from -1.25 to -0.6, for
  all examples.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the object distance nowhere. It says that the distance from object to image
  stays the same, and draws the lens at a magnification of -1. Position 1 is taken there, which
  gives 356.54 from object to image; for position 2 the object distance that gives the same length
  was calculated (magnification -0.602, or 1.661 the other way round).
- Aperture: the patent does not say for which magnification the F-number holds.
