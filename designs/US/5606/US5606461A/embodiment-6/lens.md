# Camera lens, 3 elements, 100 mm, f/4.6

- lens: US5606461A/embodiment-6
- source: US5606461A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop triplet lens". It has 3 elements
with spherical surfaces only. The focal length is 100 mm at f/4.6.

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
| 1 | 30.3921 | 9.7222 | 1.78797 / 47.53 | element 1 |
| 2 | 64.5047 | 3.125 | air |  |
| 3 | -127.0371 | 3.125 | 1.58518 / 30.24 | element 2 |
| 4 | 27.4562 | 5.2083 | air |  |
| 5 | 59.3839 | 6.25 | 1.5357 / 40.58 | element 3 |
| 6 | -55.6817 | 3.125 | air |  |
| 7 | infinity | 77.3818 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 77.24 | mm | 0.309 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
