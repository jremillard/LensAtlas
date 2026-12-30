# Camera lens, 3 elements, 9.99 mm, f/3.5

- lens: US8704938B2/example-1
- source: US8704938B2
- example: Example 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.99
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Optical device and image pickup device and
image pickup system using the same". It has 3 elements with spherical surfaces only. The focal
length is 9.99 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0139 | 1.28 | 1.72341 / 50.2 | element 1 |
| 2 | 7.6146 | 0.1923 | air |  |
| 3 | -10.5848 | 0.2367 | 1.70448 / 30.1 | element 2 |
| 4 | 3.2544 | 0.3997 | air |  |
| 5 | 10.7443 | 0.4438 | 1.81067 / 41 | element 3 |
| 6 | -6.5817 | 0.2367 | air |  |
| 7 | infinity | 7.7389 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.9902 | mm | 0.04 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
