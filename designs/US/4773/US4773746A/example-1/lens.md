# Reproduction lens, 6 elements, 100 mm, f/3.5

- lens: US4773746A/example-1
- source: US4773746A
- example: Example 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program
- magnification: 0.112

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Reading lens system". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field
of 22.5 degrees, at a magnification of 0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 931.214817 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.654 | 10.66 | 1.744 / 44.7 | element 1 |
| 2 | 170.184 | 0.25 | air |  |
| 3 | 34.457 | 13.3 | 1.83481 / 42.7 | element 2 |
| 4 | 100.64 | 3.01 | 1.80518 / 25.4 | element 3 |
| 5 | 22.36 | 29.25 | air |  |
| 6 | -24.191 | 3.01 | 1.71736 / 29.5 | element 4 |
| 7 | -43.154 | 1.2 | air |  |
| 8 | -79.03 | 9.17 | 1.7725 / 49.6 | element 5 |
| 9 | -36.449 | 0.25 | air |  |
| 10 | 421.674 | 10.61 | 1.51633 / 64.1 | element 6 |
| 11 | -79.989 | 56.373542 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.112 |  | 0.00112 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- The back focus fB: 55.18.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The object distance is not printed. It is calculated from the magnification, -0.112. The image is
  then 56.37 behind the last surface. The printed back focus fB, 55.18, would belong to a
  magnification of -0.100.
