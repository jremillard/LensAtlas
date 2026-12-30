# Fisheye lens, 5 elements, 15.808 mm, f/4

- lens: US4525038A/example-4
- source: US4525038A
- example: Example 4, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.808
- f_number: 4
- half_field_deg: 76.45
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 5 elements with spherical surfaces
only. The focal length is 15.808 mm at f/4, with a half field of 76.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.1 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.25 | 1.6 | 1.620141 / 60.33 | element 1 |
| 2 | 18.21 | 12.85 | air |  |
| 3 | 102.5 | 1.4 | 1.691 / 54.71 | element 2 |
| 4 | 14.08 | 18.66 | air |  |
| 5 | 16.79 | 3.408 | 1.7205 / 34.61 | element 3 |
| 6 | 71.13 | 5 | air |  |
| 7 | infinity | 1 | 1.54 / 60 |  |
| 8 | infinity | 5.43 | air |  |
| 9 | 49.11 | 3.608 | 1.4863 / 81.81 | element 4 |
| 10 | -8.183 | 1.96 | 1.7618 / 26.96 | element 5 |
| 11 | -17.238 | 36.995068 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.8083 | mm | 0.0632 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.9991 | mm | 0.148 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number: the patent says that its lenses are corrected up to an aperture ratio of 1:4. It names
  no other number for one example.
- Stop: the patent prints dB = 31, more than the space of 5.43 it lies in. The example before it has
  3.23 at the same place, so a decimal point is missing and 3.1 is meant.
- The F-number is the one the patent names for the invention as a whole ("1:4.5 to 1:4"), not next
  to the table.
