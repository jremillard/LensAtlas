# Camera lens, 5 elements, 100 mm, f/2.04

- lens: US4063802A/embodiment-4
- source: US4063802A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Telephotographic lens system having
short total length". It has 5 elements with spherical surfaces only. The focal length is 100 mm at
f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.654 | 7.06 | 1.72 / 50.25 | element 1 |
| 2 | 334.719 | 0.18 | air |  |
| 3 | 30.792 | 12.24 | 1.61375 / 56.36 | element 2 |
| 4 | 69.607 | 4.12 | air |  |
| 5 | 142.687 | 1.65 | 1.78472 / 25.71 | element 3 |
| 6 | 20.601 | 20.02 | air |  |
| 7 | 172.146 | 8.94 | 1.7 / 48.08 | element 4 |
| 8 | -20.589 | 1.65 | 1.58313 / 59.36 | element 5 |
| 9 | -165.147 | 51.292186 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 51.34 | mm | 0.205 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
