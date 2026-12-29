# Projection lens, 9 elements, 13.59 mm

- lens: US4426136A/example-1
- source: US4426136A
- example: Example 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.59
- numerical_aperture: 0.206
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.01

## Description

A projection lens by Nippon Kogaku K.K. from the patent "Projection lens with long working
distance". It has 9 elements with spherical surfaces only. The focal length is 13.59 mm, with a
numerical aperture of 0.206, at a magnification of -0.01.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 1315 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.599. The patent prints the
  numerical aperture, 0.206, and no F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.54 | 3 | 1.7847 / 26.1 | element 1 |
| 2 | -101.8 | 0.1 | air |  |
| 3 | -143.47 | 1.6 | 1.74443 / 49.4 | element 2 |
| 4 | 27.352 | 38.9 | air |  |
| 5 | 87.082 | 2 | 1.713 / 53.9 | element 3 |
| 6 | 17.1 | 69 | air |  |
| 7 | -150 | 7.8 | 1.62041 / 60.3 | element 4 |
| 8 | -42.712 | 9.3 | air |  |
| 9 | -173.3 | 3.7 | 1.717 / 47.9 | element 5 |
| 10 | 49.1 | 10.2 | 1.50032 / 81.9 | element 6 |
| 11 | -66.196 | 10.6 | air |  |
| 12 | 247.142 | 6.5 | 1.50032 / 81.9 | element 7 |
| 13 | -37.074 | 2.2 | 1.7495 / 35.1 | element 8 |
| 14 | -204.653 | 1.6 | air |  |
| 15 | 57.9 | 5.3 | 1.62374 / 47 | element 9 |
| 16 | -180.684 | 73.06 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.59 | mm | 0.0544 | printed | lens table of Example 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.01 |  | 0.005 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- The magnification of the projector, 100. The table runs from the screen to the object, so it is
  0.01 here.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the numerical aperture is printed for the side of the projected object, behind the last
  surface of the table.
