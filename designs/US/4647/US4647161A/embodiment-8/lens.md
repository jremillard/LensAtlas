# Fisheye lens, 6 elements, 15.486 mm, f/1

- lens: US4647161A/embodiment-8
- source: US4647161A
- example: Embodiment 8, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.486
- f_number: 4
- half_field_deg: 75.7
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 6 elements with spherical surfaces
only. The focal length is 15.486 mm at f/4, with a half field of 75.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 9 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39 | 1.5 | 1.78831 / 47.39 | element 1 |
| 2 | 17.3 | 13.67 | air |  |
| 3 | 105 | 1.4 | 1.62015 / 63.52 | element 2 |
| 4 | 14.5 | 16.65 | air |  |
| 5 | infinity | 1 | 1.54 / 60 |  |
| 6 | infinity | 1 | air |  |
| 7 | 17.17 | 1 | 1.77314 / 49.59 | element 3 |
| 8 | 12.6 | 3 | 1.69761 / 38.57 | element 4 |
| 9 | 100 | 11.41 | air |  |
| 10 | 47.8 | 3.7 | 1.48656 / 84.47 | element 5 |
| 11 | -8.58 | 1.25 | 1.7618 / 26.95 | element 6 |
| 12 | -17.77 | 36.971267 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.4858 | mm | 0.0619 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.9716 | mm | 0.148 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number: the patent names about 1:4 (at least 1:4.2) for the invention as a whole, not next to
  the table.
