# Telephoto lens, 5 elements, 100 mm, f/4

- lens: US4465345A/example-1
- source: US4465345A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Ricoh Company, Ltd. from the patent "Small-size telescopic lens". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 6.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.145 | 3.17 | 1.49831 / 65 | element 1 |
| 2 | -139.858 | 1.45 | air |  |
| 3 | -102.785 | 1.3 | 1.78472 / 25.7 | element 2 |
| 4 | 464.254 | 0.48 | air |  |
| 5 | 27.916 | 2.09 | 1.51633 / 64.2 | element 3 |
| 6 | 73.843 | 41.29 | air |  |
| 7 | -13.799 | 1.64 | 1.65844 / 50.9 | element 4 |
| 8 | 55.915 | 0.74 | air |  |
| 9 | 43.303 | 1.73 | 1.59551 / 39.2 | element 5 |
| 10 | -24.382 | 25.926341 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 25.926 | mm | 0.104 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
