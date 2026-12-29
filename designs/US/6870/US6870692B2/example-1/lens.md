# Camera lens, 6 elements, 0.81 mm, f/4

- lens: US6870692B2/example-1
- source: US6870692B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.81
- f_number: 4
- half_field_deg: 44.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Wide angle lens system". It has 6 elements
with spherical surfaces only. The focal length is 0.81 mm at f/4, with a half field of 44.65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20 | 0.3 | 1.816 / 46.62 | element 1 |
| 2 | 0.7991 | 3.4 | 1.51742 / 52.43 | element 2 |
| 3 | infinity | 0.6 | 1.51742 / 52.43 | element 3, stop |
| 4 | 1.2654 | 1 | 1.816 / 46.62 | element 4 |
| 5 | -1.0069 | 0.3 | 1.51742 / 52.43 | element 5 |
| 6 | 1.0583 | 2.832 | 1.816 / 46.62 | element 6 |
| 7 | infinity | 0.000011 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.81 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 44.65 deg | 0.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
