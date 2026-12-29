# Reproduction lens, 6 elements, 100 mm, f/3.2

- lens: US4773746A/example-2
- source: US4773746A
- example: Example 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 3.2
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program
- magnification: 0.112

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Reading lens system". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/3.2, with a half field
of 22.5 degrees, at a magnification of 0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 930.454244 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.849 | 11.39 | 1.744 / 44.7 | element 1 |
| 2 | 197.849 | 0.25 | air |  |
| 3 | 34.98 | 14.26 | 1.79952 / 42.2 | element 2 |
| 4 | 115.111 | 3.02 | 1.80518 / 25.4 | element 3 |
| 5 | 22.654 | 28.67 | air |  |
| 6 | -23.599 | 3.02 | 1.71736 / 29.5 | element 4 |
| 7 | -41.172 | 0.48 | air |  |
| 8 | -81.265 | 9.54 | 1.7725 / 49.6 | element 5 |
| 9 | -35.709 | 0.25 | air |  |
| 10 | 648.106 | 10.32 | 1.51633 / 64.1 | element 6 |
| 11 | -79.171 | 57.651807 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.112 |  | 0.00112 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- The back focus fB: 56.47.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The object distance is not printed. It is calculated from the magnification, -0.112. The image is
  then 57.65 behind the last surface. The printed back focus fB, 56.47, would belong to a
  magnification of -0.100.
