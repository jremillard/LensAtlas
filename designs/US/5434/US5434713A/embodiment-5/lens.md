# Fisheye lens, 8 elements, 15.4 mm, f/2.86

- lens: US5434713A/embodiment-5
- source: US5434713A
- example: Embodiment 5, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.4
- f_number: 2.86
- half_field_deg: 90
- magnification: -0.03333
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Nikon Corporation from the patent "Fisheye lens having a short distance
compensating function". It has 8 elements with spherical surfaces only. The focal length is 15.4 mm
at f/2.86, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 453.33 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.028 | 1.96 | 1.67025 / 57.5 | element 1 |
| 2 | 12.061 | 8 | air |  |
| 3 | 59.825 | 2.95 | 1.73038 / 25.5 | element 2 |
| 4 | 300.32 | 0.98 | air |  |
| 5 | 223.777 | 1.96 | 1.64 / 60 | element 3 |
| 6 | 17.224 | 4.9 | air |  |
| 7 | 62.981 | 9.8 | 1.72825 / 28.3 | element 4 |
| 8 | -171.273 | 2.94 | air |  |
| 9 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.78 | air |  |
| 11 | 20.191 | 3.9 | 1.4645 / 65.8 | element 5 |
| 12 | 21.788 | 1.65 | air |  |
| 13 | -76.172 | 2.8 | 1.4645 / 65.8 | element 6 |
| 14 | -17.891 | 0 | air |  |
| 15 | 42.043 | 7.36 | 1.48749 / 70.4 | element 7 |
| 16 | -13.281 | 1 | 1.86074 / 23 | element 8 |
| 17 | -21.946 | 38.5135 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.4 | mm | 0.0616 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.9996 | mm | 0.152 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.03333, like the distance of the
  image.
- The space after surface 14 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
