# Camera lens, 6 elements, 3.607 mm, f/2.2

- lens: US11163138B2/embodiment-1
- source: US11163138B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.607
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens comprising six
lenses of −+++−+ refractive powers". It has 6 elements with spherical surfaces only. The focal
length is 3.607 mm at f/2.2.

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
| 1 | 1.837 | 0.215 | 1.6713 / 19.24 | element 1 |
| 2 | 1.266 | 0.039 | air |  |
| 3 | 1.391 | 0.558 | 1.5445 / 55.99 | element 2 |
| 4 | 7.4 | 0.134 | air |  |
| 5 | 1.966 | 0.23 | 1.618 / 63.33 | element 3 |
| 6 | 2.509 | 0.399 | air |  |
| 7 | -4.131 | 0.34 | 1.702 / 40.1 | element 4 |
| 8 | -2.34 | 0.443 | air |  |
| 9 | -0.773 | 0.23 | 1.6713 / 19.24 | element 5 |
| 10 | -1.053 | 0.035 | air |  |
| 11 | 1.673 | 0.963 | 1.5352 / 56.09 | element 6 |
| 12 | 1.407 | 0.803 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.607 | mm | 0.0144 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
