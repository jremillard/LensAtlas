# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4394073A/embodiment-1
- source: US4394073A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Compact wide angle lens". It has 5 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.2855 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.422 | 8.57 | 1.77279 / 49.4 | element 1 |
| 2 | 86.715 | 5.713 | air |  |
| 3 | -193.623 | 2.857 | 1.7847 / 26.1 | element 2 |
| 4 | 44.44 | 4.571 | air |  |
| 5 | 38.296 | 9.998 | 1.62374 / 47 | element 3 |
| 6 | 108.753 | 4.285 | air |  |
| 7 | 92.359 | 11.141 | 1.8074 / 35.4 | element 4 |
| 8 | -131.181 | 12.283 | air |  |
| 9 | -22.687 | 2.857 | 1.78797 / 47.5 | element 5 |
| 10 | -42.682 | 40.415782 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.415 | mm | 0.162 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens. The middle of the space is
  taken.
