# Camera lens, 5 elements, 100 mm, f/3.2

- lens: US4488788A/embodiment-4
- source: US4488788A
- example: Embodiment 4, in text.md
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
- Stop: 6.54 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.608 | 9.9 | 1.72 / 50.34 | element 1 |
| 2 | 101.078 | 2.51 | air |  |
| 3 | -142.933 | 2.51 | 1.78472 / 25.7 | element 2 |
| 4 | 44.932 | 6.07 | air |  |
| 5 | 56.614 | 10 | 1.66446 / 35.89 | element 3 |
| 6 | -71.166 | 13.08 | air |  |
| 7 | -27.921 | 4.65 | 1.57501 / 41.51 | element 4 |
| 8 | -37.257 | 6.27 | air |  |
| 9 | -20.899 | 2.06 | 1.57501 / 41.51 | element 5 |
| 10 | -28.224 | 43.124817 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | -236.8 | mm | 1.89 | printed | lens table of Embodiment 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -156.1 | mm | 1.25 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 43.125 | mm | 0.173 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the front group, the first three lenses. The middle of the
  space is taken.
