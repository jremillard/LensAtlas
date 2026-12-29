# Camera lens, 5 elements, 100 mm, f/3.2

- lens: US4488788A/embodiment-2
- source: US4488788A
- example: Embodiment 2, in text.md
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
- Stop: 5.445 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.278 | 9.71 | 1.713 / 53.94 | element 1 |
| 2 | 105 | 2.41 | air |  |
| 3 | -140.182 | 2.74 | 1.78472 / 25.7 | element 2 |
| 4 | 46.144 | 6.33 | air |  |
| 5 | 55.58 | 9.86 | 1.65446 / 33.72 | element 3 |
| 6 | -68.221 | 10.89 | air |  |
| 7 | -36.032 | 4.64 | 1.57501 / 41.51 | element 4 |
| 8 | -46.076 | 5.6 | air |  |
| 9 | -20.242 | 2.92 | 1.5927 / 35.45 | element 5 |
| 10 | -30.898 | 44.496494 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -345.8 | mm | 2.77 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -110.3 | mm | 0.882 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.497 | mm | 0.178 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the front group, the first three lenses. The middle of the
  space is taken.
