# Fisheye lens, 6 elements, 15.183 mm, f/1

- lens: US4647161A/embodiment-2
- source: US4647161A
- example: Embodiment 2, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.183
- f_number: 4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 6 elements with spherical surfaces
only. The focal length is 15.183 mm at f/4, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.7 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58 | 1.6 | 1.62041 / 60.33 | element 1 |
| 2 | 21 | 12.8 | air |  |
| 3 | 115 | 1.4 | 1.6583 / 57.26 | element 2 |
| 4 | 14.4 | 18.8 | air |  |
| 5 | 18 | 3.52 | 1.71736 / 29.51 | element 3 |
| 6 | 58.8 | 11.62 | air |  |
| 7 | 60 | 3.86 | 1.57957 / 53.71 | element 4 |
| 8 | -8.73 | 1.73 | 1.84666 / 23.83 | element 5 |
| 9 | -25 | 0.1 | air |  |
| 10 | -30 | 1.8 | 1.7495 / 34.95 | element 6 |
| 11 | -20 | 36.822877 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.1832 | mm | 0.0607 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.8231 | mm | 0.147 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number: the patent names about 1:4 (at least 1:4.2) for the invention as a whole, not next to
  the table.
