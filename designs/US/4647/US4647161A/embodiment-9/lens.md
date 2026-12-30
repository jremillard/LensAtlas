# Fisheye lens, 6 elements, 14.414 mm, f/1

- lens: US4647161A/embodiment-9
- source: US4647161A
- example: Embodiment 9, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.414
- f_number: 4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 6 elements with spherical surfaces
only. The focal length is 14.414 mm at f/4, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.7 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.45 | 1.6 | 1.6968 / 55.41 | element 1 |
| 2 | 18.26 | 13.86 | air |  |
| 3 | 74.25 | 1.4 | 1.69673 / 56.42 | element 2 |
| 4 | 14.01 | 17.12 | air |  |
| 5 | infinity | 1 | 1.54 / 60 |  |
| 6 | infinity | 1 | air |  |
| 7 | 16.5 | 0.9 | 1.6779 / 55.2 | element 3 |
| 8 | 11.9 | 2.5 | 1.68064 / 37.18 | element 4 |
| 9 | 78 | 10.87 | air |  |
| 10 | 48.51 | 3.58 | 1.48656 / 84.47 | element 5 |
| 11 | -8.3 | 1.75 | 1.80518 / 25.43 | element 6 |
| 12 | -16.3844 | 36.897669 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.4138 | mm | 0.0577 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.9519 | mm | 0.148 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number: the patent names about 1:4 (at least 1:4.2) for the invention as a whole, not next to
  the table.
