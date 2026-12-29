# Reproduction lens, 6 elements, 1 mm, f/4

- lens: US4943146A/example-1
- source: US4943146A
- example: Example 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4
- half_field_deg: not given
- magnification: -0.126
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Reading lens system". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/4. It is used at a
magnification of -0.126.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 8.404097 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.641 | 0.082 | 1.71615 / 53.6 | element 1 |
| 2 | 1.724 | 0.002 | air |  |
| 3 | 0.299 | 0.093 | 1.77621 / 49.3 | element 2 |
| 4 | 0.493 | 0.023 | 1.72311 / 29.3 | element 3 |
| 5 | 0.214 | 0.327 | air |  |
| 6 | -0.263 | 0.023 | 1.72311 / 29.3 | element 4 |
| 7 | -0.626 | 0.083 | 1.77621 / 49.3 | element 5 |
| 8 | -0.327 | 0.002 | air |  |
| 9 | 12.685 | 0.068 | 1.71615 / 53.6 | element 6 |
| 10 | -0.852 | 0.691 | air |  |
| 11 | infinity | 0.016 | 1.51825 / 63.9 |  |
| 12 | infinity | -0.0007505856 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.126 but no object distance. The object distance and the
  last thickness are calculated from it.
