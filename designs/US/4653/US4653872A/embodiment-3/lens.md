# Camera lens, 13 elements, 12.5 mm, f/1.6

- lens: US4653872A/embodiment-3
- source: US4653872A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.5
- f_number: 1.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Athermalized zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 12.5 mm at f/1.6.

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
| 1 | 171.794 | 1.4 | 1.5914 / 31 | element 1 |
| 2 | 44.763 | 10.5 | 1.4911 / 56.6 | element 2 |
| 3 | -166.58 | 0.2 | air |  |
| 4 | 51.712 | 5 | 1.4911 / 56.6 | element 3 |
| 5 | 524.796 | 1.765 | air |  |
| 6 | 64.079 | 1 | 1.4911 / 56.6 | element 4 |
| 7 | 18.833 | 6.8 | air |  |
| 8 | -31.706 | 1 | 1.4911 / 56.6 | element 5 |
| 9 | 14.579 | 3.5 | 1.5914 / 31 | element 6 |
| 10 | 31.257 | 44.91 | air |  |
| 11 | 34.936 | 5 | 1.4911 / 56.6 | element 7 |
| 12 | -35.182 | 0.1 | air |  |
| 13 | 19.512 | 9 | 1.5014 / 56.6 | element 8 |
| 14 | -17.161 | 1 | 1.5914 / 31 | element 9 |
| 15 | 57.128 | 2.136 | air |  |
| 16 | -19.28 | 1 | 1.4911 / 56.6 | element 10 |
| 17 | 11.647 | 11.6 | air |  |
| 18 | 108.097 | 5 | 1.4911 / 56.6 | element 11 |
| 19 | -14.194 | 0.1 | air |  |
| 20 | 25.312 | 7 | 1.4911 / 56.6 | element 12 |
| 21 | -11.895 | 1 | 1.5914 / 31 | element 13 |
| 22 | -88.022 | 20.20782 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.22 | mm | 0.0809 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
