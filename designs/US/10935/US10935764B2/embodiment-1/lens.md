# Camera lens, 6 elements, 4.271 mm, f/2.2

- lens: US10935764B2/embodiment-1
- source: US10935764B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.271
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements with spherical surfaces only. The focal length is 4.271 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.936 | 0.469 | 1.5449 / 55.93 | element 1 |
| 2 | 10.393 | 0.04 | air |  |
| 3 | 5.119 | 0.25 | 1.8081 / 22.76 | element 2 |
| 4 | 3.612 | 0.409 | air |  |
| 5 | -3.608 | 0.23 | 1.6613 / 20.37 | element 3 |
| 6 | -9.985 | 0.075 | air |  |
| 7 | 5.966 | 0.519 | 1.5352 / 56.09 | element 4 |
| 8 | -24.316 | 0.639 | air |  |
| 9 | 12.583 | 0.596 | 1.5352 / 56.09 | element 5 |
| 10 | -1.881 | 0.767 | air |  |
| 11 | -1.96 | 0.31 | 1.755 / 52.32 | element 6 |
| 12 | 7.198 | 0.221 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.271 | mm | 0.0171 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
