# Reproduction lens, 6 elements, 43 mm, f/3.5

- lens: US5040884A/embodiment-4
- source: US5040884A
- example: Embodiment 4, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43
- f_number: 3.5
- half_field_deg: 19.4
- magnification: -0.112
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Reading lens system for use in scanner".
It has 6 elements with spherical surfaces only. The focal length is 43 mm at f/3.5, with a half
field of 19.4 degrees. It is used at a magnification of -0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 404.8449 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.768 | 6.893 | 1.816 / 46.62 | element 1 |
| 2 | 74.088 | 1.804 | 1.84666 / 23.89 | element 2 |
| 3 | 30.672 | 0.5 | air |  |
| 4 | 12.338 | 1.785 | 1.84666 / 23.89 | element 3 |
| 5 | 9.418 | 3.897 | air |  |
| 6 | infinity | 6.347 | air | stop |
| 7 | -8.184 | 1.693 | 1.84666 / 23.89 | element 4 |
| 8 | -10.303 | 0.5 | air |  |
| 9 | -66.608 | 2.191 | 1.84666 / 23.89 | element 5 |
| 10 | 338.658 | 5.676 | 1.816 / 46.62 | element 6 |
| 11 | -19.649 | 27.811 | air |  |
| 12 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 13 | infinity | 1.261075 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.112 but no object distance. The object distance and the
  last thickness are calculated from it.
