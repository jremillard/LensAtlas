# Fisheye lens, 6 elements, 15.524 mm, f/1

- lens: US4647161A/embodiment-6
- source: US4647161A
- example: Embodiment 6, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.524
- f_number: 4
- half_field_deg: 76.5
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 6 elements with spherical surfaces
only. The focal length is 15.524 mm at f/4, with a half field of 76.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 9 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.69 | 1.5 | 1.744 / 44.77 | element 1 |
| 2 | 17.5 | 13.44 | air |  |
| 3 | 97 | 1.4 | 1.6583 / 57.26 | element 2 |
| 4 | 14 | 16.6 | air |  |
| 5 | infinity | 1 | 1.54 / 60 |  |
| 6 | infinity | 1 | air |  |
| 7 | 16.75 | 3.4 | 1.68134 / 31.94 | element 3 |
| 8 | 90 | 11.53 | air |  |
| 9 | 49.3 | 3.6 | 1.48656 / 84.47 | element 4 |
| 10 | -8.75 | 0.65 | 1.7847 / 26.08 | element 5 |
| 11 | -24.2 | 0.1 | air |  |
| 12 | -34.2 | 1.2 | 1.80741 / 31.61 | element 6 |
| 13 | -22.5 | 37.182219 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.5235 | mm | 0.0621 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.1825 | mm | 0.149 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number: the patent names about 1:4 (at least 1:4.2) for the invention as a whole, not next to
  the table.
