# Camera lens, 4 elements, 4.5 mm, f/2.83

- lens: US7548385B2/embodiment-7
- source: US7548385B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 2.83
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Wide-angle lens system". It has 4 elements with
spherical surfaces only. The focal length is 4.5 mm at f/2.83, with a half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.05 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.75 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 3.6 | 6.27 | air |  |
| 3 | 7.241 | 4.1 | 1.6935 / 53.2 | element 2 |
| 4 | -26.65 | 1.75 | air |  |
| 5 | 8.8 | 2.45 | 1.7725 / 49.6 | element 3 |
| 6 | -5.31 | 0.2 | air |  |
| 7 | -4.161 | 0.6 | 1.92286 / 18.9 | element 4 |
| 8 | -15.904 | 6.075921 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 6.08 | mm | 0.0243 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
