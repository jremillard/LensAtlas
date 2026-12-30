# Camera lens, 6 elements, 67.99 mm, f/2.5

- lens: US7542219B2/embodiment-5
- source: US7542219B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 67.99
- f_number: 2.5
- half_field_deg: 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Intermediate telephoto lens system". It has 6
elements with spherical surfaces only. The focal length is 67.99 mm at f/2.5, with a half field of
12.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.004 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.873 | 4.09 | 1.6968 / 55.5 | element 1 |
| 2 | 100.644 | 0.1 | air |  |
| 3 | 19.797 | 4.01 | 1.6968 / 55.5 | element 2 |
| 4 | 31.44 | 3.77 | air |  |
| 5 | 38.718 | 2.14 | 1.79127 / 25.5 | element 3 |
| 6 | 13.758 | 7.99 | air |  |
| 7 | -24.484 | 1 | 1.71337 / 29 | element 4 |
| 8 | -73.439 | 1.61 | 1.53168 / 64.5 | element 5 |
| 9 | -43.387 | 0.19 | air |  |
| 10 | 89.343 | 2.63 | 1.77573 / 29.7 | element 6 |
| 11 | -46.18 | 41.030374 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.99 | mm | 0.272 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.98 | mm | 0.164 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
