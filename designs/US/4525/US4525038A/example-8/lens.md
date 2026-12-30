# Fisheye lens, 5 elements, 14.385 mm, f/4

- lens: US4525038A/example-8
- source: US4525038A
- example: Example 8, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.385
- f_number: 4
- half_field_deg: 85.4
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 5 elements with spherical surfaces
only. The focal length is 14.385 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.45 | 1.6 | 1.6986 / 55.41 | element 1 |
| 2 | 18.256 | 13.86 | air |  |
| 3 | 74.25 | 1.4 | 1.6968 / 56.18 | element 2 |
| 4 | 14.0085 | 18.81 | air |  |
| 5 | 16.4835 | 3.374 | 1.6727 / 32.21 | element 3 |
| 6 | 81.18 | 5 | air |  |
| 7 | infinity | 1 | 1.54 / 60 |  |
| 8 | infinity | 5.35 | air |  |
| 9 | 48.51 | 3.572 | 1.48656 / 84.47 | element 4 |
| 10 | -8.3061 | 1.782 | 1.80518 / 25.43 | element 5 |
| 11 | -16.3944 | 36.994708 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.3854 | mm | 0.0575 | printed | lens table of Example 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.9973 | mm | 0.148 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Stop: the patent prints dB = 3.0 and explains it as the distance from the surface before the stop.
- Field: a fisheye lens; the patent prints a full angle of at most 170.8 degrees.
