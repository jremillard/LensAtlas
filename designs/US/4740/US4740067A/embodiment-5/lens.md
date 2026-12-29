# Projection lens, 5 elements, 32 mm, f/4

- lens: US4740067A/embodiment-5
- source: US4740067A
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 32
- f_number: 4
- half_field_deg: 12.8
- wavelength_um: 0.5876
- reading: program
- magnification: 0.04

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Projection lens system". It
has 5 elements with spherical surfaces only. The focal length is 32 mm at f/4, with a half field of
12.8 degrees, at a magnification of 0.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 825.641292 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.287 | 3.5 | 1.66755 / 41.98 | element 1, stop |
| 2 | -9.838 | 1.198 | 1.70154 / 41.15 | element 2 |
| 3 | 38.145 | 2.299 | air |  |
| 4 | 24.172 | 1 | 1.78472 / 25.75 | element 3 |
| 5 | 9.73 | 9.836 | air |  |
| 6 | 30.327 | 2.8 | 1.4952 / 79.74 | element 4 |
| 7 | -19.253 | 1 | air |  |
| 8 | 12.587 | 6 | 1.6405 / 60.08 | element 5 |
| 9 | 8.998 | 13 | air |  |
| 10 | infinity | 3 | 1.5168 / 64.12 | glass plate |
| 11 | infinity | 2.526226 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | lens table of Embodiment 5 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.04 |  | 0.005 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent does not print the object distance. It is calculated from the magnification, -0.040.
  The object is the screen.
