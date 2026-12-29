# Copying lens, 5 elements, 88.47 mm, f/8

- lens: US4735496A/example-1
- source: US4735496A
- example: Example 1, in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 88.47
- f_number: 8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Five-element copying zoom
lens system". It has 5 elements with spherical surfaces only. The focal length is 88.47 mm at f/8.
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
| 1 | 88.47 | 8 | not given | 166.090248 | 2 | 2.222 | 165.539505 |
| 2 | not given | 8 | not given | 207.504295 | 4.551 | 5.056 | 118.745097 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.446 | 1.254 | 1.80518 / 25.4 | element 1 |
| 2 | -86.176 | d2 | air |  |
| 3 | 17.2 | 5.08 | 1.83481 / 42.7 | element 2 |
| 4 | 14.726 | 3.94 | air |  |
| 5 | 41.158 | 3.185 | 1.6779 / 55.3 | element 3 |
| 6 | -41.158 | 3.94 | air |  |
| 7 | -14.726 | 5.06 | 1.83481 / 42.7 | element 4 |
| 8 | -17.2 | d8 | air |  |
| 9 | 86.176 | 1.254 | 1.80518 / 25.4 | element 5 |
| 10 | 46.446 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 88.47 | mm | 0.354 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Half viewing angles of the order of 20 to 30 degrees and magnifications from -1.25 to -0.6, for
  all examples.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the object distance nowhere. It says that the distance from object to image
  stays the same, and draws the lens at a magnification of -1. Position 1 is taken there, which
  gives 359.56 from object to image; for position 2 the object distance that gives the same length
  was calculated (magnification -0.6021, or 1.661 the other way round).
- Aperture: the patent does not say for which magnification the F-number holds.
