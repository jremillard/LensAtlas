# Laser scanning lens, 4 elements, 100 mm, f/6

- lens: US6894848B2/embodiment-1-lens-table-4
- source: US6894848B2
- example: Embodiment 1 lens table 4, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Fujinon Corporation from the patent "Image scanning lens and image scanning
device that uses same". It has 4 elements with spherical surfaces only. The focal length is 100 mm
at f/6, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.9 | 8.24 | 1.618 / 63.4 | element 1 |
| 2 | 105.29 | 1.47 | air |  |
| 3 | -186.51 | 3.78 | 1.65412 / 39.7 | element 2 |
| 4 | 29.37 | 5.34 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 73.67 | 14.69 | 1.816 / 46.6 | element 3 |
| 7 | -25.64 | 0.46 | air |  |
| 8 | -22.68 | 3.8 | 1.58144 / 40.7 | element 4 |
| 9 | 411.67 | 75.40241 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
