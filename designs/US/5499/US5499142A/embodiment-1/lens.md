# Camera lens, 4 elements, 38 mm, f/2.05

- lens: US5499142A/embodiment-1
- source: US5499142A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38
- f_number: 2.05
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large aperture wide angle type photographic lens
system". It has 4 elements with spherical surfaces only. The focal length is 38 mm at f/2.05.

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
| 1 | 16.464 | 3.5 | 1.84042 / 43.34 | element 1 |
| 2 | 48.468 | 1.5 | air |  |
| 3 | -56.796 | 1.4 | 1.73038 / 25.48 | element 2 |
| 4 | 23.592 | 2.6 | air |  |
| 5 | infinity | 1 | air |  |
| 6 | 30.852 | 8 | 1.84042 / 43.34 | element 3 |
| 7 | -44.431 | 2 | air |  |
| 8 | infinity | 7.6 | air |  |
| 9 | -10.716 | 1.6 | 1.60342 / 38.05 | element 4 |
| 10 | -17.5207 | 14.713 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.71 | mm | 0.0588 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
