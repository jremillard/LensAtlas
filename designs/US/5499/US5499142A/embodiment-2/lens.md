# Camera lens, 4 elements, 38 mm, f/2.05

- lens: US5499142A/embodiment-2
- source: US5499142A
- example: Embodiment 2, in text.md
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
| 1 | 16.0816 | 3.4 | 1.79668 / 45.37 | element 1 |
| 2 | 52.6276 | 1.5 | air |  |
| 3 | -54.2093 | 1.4 | 1.73038 / 25.48 | element 2 |
| 4 | 23.6858 | 2.6 | air |  |
| 5 | infinity | 1 | air |  |
| 6 | 30.9467 | 7.8 | 1.84042 / 43.34 | element 3 |
| 7 | -43.7106 | 2.2 | air |  |
| 8 | infinity | 7.4 | air |  |
| 9 | -10.6428 | 1.6 | 1.61293 / 36.99 | element 4 |
| 10 | -17.3787 | 14.8661 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.87 | mm | 0.0595 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
