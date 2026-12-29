# Camera lens, 5 elements, 100 mm, f/3.2

- lens: US4488788A/embodiment-3
- source: US4488788A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.2
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Small-size wide angle lens". It has 5 elements
with spherical surfaces only. The focal length is 100 mm at f/3.2, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.55 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.361 | 8.73 | 1.717 / 47.99 | element 1 |
| 2 | 108.605 | 2.47 | air |  |
| 3 | -155.356 | 3.15 | 1.78472 / 25.71 | element 2 |
| 4 | 46.863 | 6.57 | air |  |
| 5 | 63.168 | 11.45 | 1.70154 / 41.1 | element 3 |
| 6 | -75.701 | 11.1 | air |  |
| 7 | -35.211 | 3.45 | 1.51633 / 64.15 | element 4 |
| 8 | -45.591 | 5.83 | air |  |
| 9 | -21.005 | 3 | 1.65844 / 50.85 | element 5 |
| 10 | -31.237 | 44.140748 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | -337.8 | mm | 2.7 | printed | lens table of Embodiment 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -110.2 | mm | 0.882 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.141 | mm | 0.177 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the front group, the first three lenses. The middle of the
  space is taken.
