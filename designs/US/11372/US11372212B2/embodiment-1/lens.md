# Camera lens, 6 elements, 4.101 mm, f/1.75

- lens: US11372212B2/embodiment-1
- source: US11372212B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.101
- f_number: 1.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens including six
lenses of +-+-+- refractive powers". It has 6 elements with spherical surfaces only. The focal
length is 4.101 mm at f/1.75.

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
| 1 | 9.39 | 0.309 | 1.5467 / 55.82 | element 1 |
| 2 | -7.881 | 0.028 | air |  |
| 3 | 2.662 | 0.41 | 1.6781 / 19.39 | element 2 |
| 4 | 2.027 | 0.227 | air |  |
| 5 | 70.64 | 0.612 | 1.5467 / 55.82 | element 3 |
| 6 | -4.274 | 0.571 | air |  |
| 7 | 3.507 | 0.26 | 1.6516 / 22.54 | element 4 |
| 8 | 2.445 | 0.274 | air |  |
| 9 | 7.907 | 0.841 | 1.5467 / 55.82 | element 5 |
| 10 | -2.477 | 0.612 | air |  |
| 11 | 3.95 | 0.426 | 1.5461 / 56.03 | element 6 |
| 12 | 1.176 | 0.637 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.228 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.101 | mm | 0.0164 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
