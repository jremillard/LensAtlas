# Camera lens, 4 elements, 4.57 mm, f/2.83

- lens: US7548385B2/embodiment-2
- source: US7548385B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 2.83
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Wide-angle lens system". It has 4 elements with
spherical surfaces only. The focal length is 4.57 mm at f/2.83, with a half field of 36.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.67 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.828 | 1.3 | 1.58913 / 61.2 | element 1 |
| 2 | 4.111 | 10.17 | air |  |
| 3 | infinity | 1.51 | 1.7859 / 44.2 | element 2 |
| 4 | -11.634 | 3.62 | air |  |
| 5 | 12.748 | 3.93 | 1.741 / 52.7 | element 3 |
| 6 | -5.452 | 0.06 | air |  |
| 7 | -5.3 | 1 | 1.92286 / 18.9 | element 4 |
| 8 | -13.823 | 8.270546 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.27 | mm | 0.0331 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
