# Converter lens, 7 elements, -204.04 mm

- lens: US11428910B2/example-3
- source: US11428910B2
- example: Example 3, in text.md
- type: converter lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -204.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by CANON KABUSHIKI KAISHA from the patent "Converter lens, interchangeable lens,
and image-capturing apparatus". It has 7 elements with spherical surfaces only. The focal length is
-204.04 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.32 | 1.85478 / 24.8 | element 1 |
| 2 | -58.256 | 3.22 | air |  |
| 3 | -56.595 | 1.3 | 1.7725 / 49.6 | element 2 |
| 4 | 68.517 | 6.43 | 1.60342 / 38 | element 3 |
| 5 | -42.322 | 1.3 | 2.001 / 29.1 | element 4 |
| 6 | -351.582 | 3.55 | air |  |
| 7 | -61.01 | 9.54 | 1.51742 / 52.4 | element 5 |
| 8 | -20.182 | 1.65 | 1.95375 / 32.3 | element 6 |
| 9 | -73.911 | 2.85 | air |  |
| 10 | -70.983 | 7.36 | 1.6398 / 34.5 | element 7 |
| 11 | -28.545 | -273.310546 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -204.04 | mm | 0.816 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- A converter works only behind its master lens, so there is no own stop and field. Magnification in
  the patent: 1.4.
