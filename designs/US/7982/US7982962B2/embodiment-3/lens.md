# Camera lens, 4 elements, 1 mm, f/4

- lens: US7982962B2/embodiment-3
- source: US7982962B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 43.96
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asia Optical Co., Inc. from the patent "Lens module of scanner". It has 4 elements
with spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 43.96 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.012 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4439 | 0.0706 | 1.6691 / 55.4183 | element 1 |
| 2 | -2.1998 | 0.0052 | air |  |
| 3 | -0.9247 | 0.0912 | 1.6477 / 33.7928 | element 2 |
| 4 | 0.4949 | 0.012 | air |  |
| 5 | 0.8286 | 0.3126 | 1.7725 / 49.5984 | element 3 |
| 6 | -0.9472 | 0.3017 | air |  |
| 7 | -0.2078 | 0.0579 | 1.5407 / 47.2271 | element 4 |
| 8 | -0.4035 | 0.249 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field are the one the patent names for the invention as a whole, not next to
  the table.
