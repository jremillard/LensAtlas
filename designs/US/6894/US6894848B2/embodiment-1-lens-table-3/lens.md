# Laser scanning lens, 4 elements, 100 mm, f/6

- lens: US6894848B2/embodiment-1-lens-table-3
- source: US6894848B2
- example: Embodiment 1 lens table 3, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 23.05
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Fujinon Corporation from the patent "Image scanning lens and image scanning
device that uses same". It has 4 elements with spherical surfaces only. The focal length is 100 mm
at f/6, with a half field of 23.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.3 | 11.95 | 1.618 / 63.4 | element 1 |
| 2 | 49.47 | 2.03 | air |  |
| 3 | -107.37 | 4.95 | 1.6668 / 33 | element 2 |
| 4 | 31.35 | 1.65 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 47.5 | 15.22 | 1.83481 / 42.7 | element 3 |
| 7 | -27.59 | 0.49 | air |  |
| 8 | -24.65 | 2.28 | 1.65412 / 39.7 | element 4 |
| 9 | -162.07 | 76.07858 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
