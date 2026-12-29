# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US4221467A/embodiment-1
- source: US4221467A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Company Limited from the patent "Wide-angle photographic camera
lens system". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.8,
with a half field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.217 | 0.107 | 1.72 / 42.08 | element 1 |
| 2 | 9.684 | 0.004 | air |  |
| 3 | 1.663 | 0.135 | 1.61342 / 57.41 | element 2 |
| 4 | 0.367 | 0.453 | air |  |
| 5 | 0.872 | 0.362 | 1.762 / 40.2 | element 3 |
| 6 | -1.116 | 0.068 | air |  |
| 7 | -0.844 | 0.035 | 1.78472 / 25.71 | element 4 |
| 8 | 1.127 | 0.053 | air |  |
| 9 | -1.523 | 0.08 | 1.61375 / 56.36 | element 5 |
| 10 | -0.574 | 0.004 | air |  |
| 11 | 11.444 | 0.068 | 1.61272 / 58.75 | element 6 |
| 12 | -0.94 | 1.331534 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.333 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives F/2.8 and a full angle of about 55 degrees for the lenses of this invention,
  not for this table alone.
