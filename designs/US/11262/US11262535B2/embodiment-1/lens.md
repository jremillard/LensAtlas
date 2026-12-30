# Camera lens, 6 elements, 3.648 mm, f/1.79

- lens: US11262535B2/embodiment-1
- source: US11262535B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.648
- f_number: 1.79
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements with spherical surfaces only. The focal length is 3.648 mm at f/1.79.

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
| 1 | 2.004 | 0.551 | 1.5444 / 55.82 | element 1 |
| 2 | 2.453 | 0.26 | air |  |
| 3 | 6.412 | 0.25 | 1.67 / 19.39 | element 2 |
| 4 | 2.431 | 0.035 | air |  |
| 5 | 2.517 | 0.764 | 1.5444 / 55.82 | element 3 |
| 6 | -6.853 | 0.093 | air |  |
| 7 | 1.818 | 0.36 | 1.615 / 25.92 | element 4 |
| 8 | 2.363 | 0.714 | air |  |
| 9 | 5.786 | 0.78 | 1.5444 / 55.82 | element 5 |
| 10 | 8.968 | 0.479 | air |  |
| 11 | 2.417 | 0.266 | 1.5346 / 55.69 | element 6 |
| 12 | 1.254 | 0.463 | air |  |
| 13 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.003 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.648 | mm | 0.0146 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
