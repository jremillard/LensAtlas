# Camera lens, 13 elements, 60.05 mm, f/4.08

- lens: US7880797B2/embodiment-2
- source: US7880797B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.05
- f_number: 4.08
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Tilt lens system and image pickup apparatus". It
has 13 elements with spherical surfaces only. The focal length is 60.05 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.572 behind surface 19, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -487.139 | 1.419 | 1.83481 / 42.7 | element 1 |
| 2 | 29.473 | 12.83 | air |  |
| 3 | 53.775 | 3.8 | 1.834 / 37.3 | element 2 |
| 4 | -73.478 | 20.04 | air |  |
| 5 | infinity | 9 | air | stop |
| 6 | -28.607 | 1.29 | 1.84666 / 23.8 | element 3 |
| 7 | 64.741 | 11 | 1.48749 / 70.4 | element 4 |
| 8 | -30.535 | 0.2 | air |  |
| 9 | 410.431 | 3.357 | 1.90366 / 31.3 | element 5 |
| 10 | -53.519 | 1.738 | air |  |
| 11 | 27.456 | 4.073 | 1.90366 / 31.3 | element 6 |
| 12 | infinity | 0.9 | 1.78472 / 25.7 | element 7 |
| 13 | 25 | 5.3 | air |  |
| 14 | 85.165 | 1.2 | 1.883 / 40.8 | element 8 |
| 15 | 21.152 | 7.5 | 1.62004 / 36.3 | element 9 |
| 16 | -98.126 | 1.839 | air |  |
| 17 | 179.755 | 3.537 | 1.71736 / 29.5 | element 10 |
| 18 | -35.462 | 1.2 | 1.883 / 40.8 | element 11 |
| 19 | 165.604 | 1.144 | air |  |
| 20 | -113.231 | 1.2 | 1.90366 / 31.3 | element 12 |
| 21 | 113.231 | 0.324 | air |  |
| 22 | 47.726 | 3.005 | 1.497 / 81.6 | element 13 |
| 23 | 156.071 | 48.156 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.05 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
