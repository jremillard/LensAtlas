# Reproduction lens, 6 elements, 1 mm, f/2.8

- lens: US4206975A/embodiment-4
- source: US4206975A
- example: Embodiment 4, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program
- magnification: 0.112

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type wide-angle lens
system". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 31.5 degrees, at a magnification of 0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8.939405 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4578 | 0.1697 | 1.51633 / 64.15 | element 1 |
| 2 | 0.8333 | 0.4441 | air |  |
| 3 | 0.7328 | 0.2532 | 1.72 / 43.7 | element 2 |
| 4 | -3.7826 | 0.1466 | air |  |
| 5 | -0.497 | 0.0536 | 1.74077 / 27.79 | element 3 |
| 6 | 1.6987 | 0.0288 | air |  |
| 7 | -3.1388 | 0.154 | 1.755 / 52.33 | element 4 |
| 8 | -0.5253 | 0.0329 | air |  |
| 9 | 4.8094 | 0.1143 | 1.755 / 52.33 | element 5 |
| 10 | -1.4993 | 0.0774 | air |  |
| 11 | 1.8969 | 0.0869 | 1.53172 / 48.9 | element 6 |
| 12 | 1.2516 | 0.9028 | air |  |
| 13 | infinity | 0.0426 | 1.51633 / 64.15 |  |
| 14 | infinity | -0.000169 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.112 |  | 0.00112 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives a full angle of about 63 degrees for the lenses of this invention, not for
  this table alone.
- The patent does not print the object distance. It was calculated from the printed magnification of
  -0.112. The image then lies on the back of the last plate.
