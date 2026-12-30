# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US4221467A/embodiment-3
- source: US4221467A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 27.5
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Olympus Optical Company Limited from the patent "Wide-angle photographic camera
lens system". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.8,
with a half field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.967 | 0.111 | 1.75453 / 35.27 | element 1 |
| 2 | 23.813 | 0.004 | air |  |
| 3 | 1.496 | 0.138 | 1.6152 / 58.75 | element 2 |
| 4 | 0.345 | 0.365 | air |  |
| 5 | 0.895 | 0.363 | 1.79917 / 45.27 | element 3 |
| 6 | -1.725 | 0.068 | air |  |
| 7 | -1.787 | 0.035 | 1.79192 / 25.71 | element 4 |
| 8 | 1.047 | 0.053 | air |  |
| 9 | -1.203 | 0.083 | 1.61934 / 62.79 | element 5 |
| 10 | -0.581 | 0.004 | air |  |
| 11 | 31.956 | 0.069 | 1.61934 / 62.79 | element 6 |
| 12 | -0.872 | 1.329748 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.333 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives F/2.8 and a full angle of about 55 degrees for the lenses of this invention,
  not for this table alone.
- Index: the patent does not say for which light it is. All 5 glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.61934 is the glass with 1.61700 at the
  d line.
