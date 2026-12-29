# Projection lens, 7 elements, 21.02 mm

- lens: US4426136A/example-3
- source: US4426136A
- example: Example 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.02
- numerical_aperture: 0.207
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.02

## Description

A projection lens by Nippon Kogaku K.K. from the patent "Projection lens with long working
distance". It has 7 elements with spherical surfaces only. The focal length is 21.02 mm, with a
numerical aperture of 0.207, at a magnification of -0.02.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1015.55 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.702. The patent prints the
  numerical aperture, 0.207, and no F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.68 | 3.5 | 1.7847 / 26.1 | element 1 |
| 2 | -197.026 | 0.7 | air |  |
| 3 | 485.158 | 2.1 | 1.77279 / 49.4 | element 2 |
| 4 | 23.55 | 14.7 | air |  |
| 5 | 33.97 | 2.7 | 1.67025 / 57.5 | element 3 |
| 6 | 15.75 | 59.8 | air |  |
| 7 | -85.15 | 5 | 1.6228 / 56.9 | element 4 |
| 8 | -34.63 | 8.3 | air |  |
| 9 | 500 | 3.1 | 1.75692 / 31.7 | element 5 |
| 10 | 34.24 | 6.5 | 1.50032 / 81.9 | element 6 |
| 11 | -67.459 | 10.7 | air |  |
| 12 | 38 | 3.6 | 1.62041 / 60.3 | element 7 |
| 13 | 167.537 | 63.76 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.02 | mm | 0.0841 | printed | lens table of Example 3 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.02 |  | 0.005 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- The magnification of the projector, 50. The table runs from the screen to the object, so it is
  0.02 here.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the numerical aperture is printed for the side of the projected object, behind the last
  surface of the table.
