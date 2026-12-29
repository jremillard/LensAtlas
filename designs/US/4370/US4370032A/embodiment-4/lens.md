# Projection lens, 4 elements, 1 mm, f/4

- lens: US4370032A/embodiment-4
- source: US4370032A
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 21
- wavelength_um: 0.546074
- reading: program
- magnification: -0.0893

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projection lens". It has 4 elements
with spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 21 degrees, at a
magnification of -0.0893.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.546074 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at a distance of 11.970432 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4323 | 0.1197 | 1.69401 / 54.8 | element 1 |
| 2 | -3.3637 | 0.0589 | air |  |
| 3 | -0.5976 | 0.0254 | 1.61686 / 37 | element 2 |
| 4 | 0.3672 | 0.0573 | air |  |
| 5 | -3.6595 | 0.0365 | 1.70443 / 30.1 | element 3 |
| 6 | 0.3529 | 0.1636 | 1.81077 / 40.9 | element 4 |
| 7 | -0.5417 | 0.90206 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.0893 |  | 0.000893 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent does not print the object distance. It was calculated from the printed magnification of
  -0.0893.
- The Abbe numbers are those of the d line: the indices are those of common glasses at the e line,
  and their Abbe numbers at the d line are the printed ones.
