# Camera lens, 6 elements, 100 mm, f/2.5

- lens: US4390252A/embodiment-1
- source: US4390252A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Gauss type photographic lens". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.5, with a half field of 15
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 12.875 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.13 | 5.5 | 1.7481 / 52.3 | element 1 |
| 2 | 165 | 0.13 | air |  |
| 3 | 37.25 | 12.5 | 1.67025 / 57.5 | element 2 |
| 4 | 575 | 7.25 | 1.61293 / 36.9 | element 3 |
| 5 | 23.13 | 25.75 | air |  |
| 6 | -28.63 | 1.88 | 1.75692 / 31.7 | element 4 |
| 7 | 312.5 | 8.38 | 1.744 / 44.9 | element 5 |
| 8 | -38.88 | 11 | air |  |
| 9 | 218.75 | 5.63 | 1.79668 / 45.4 | element 6 |
| 10 | -85.08 | 48.204732 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 48.35 | mm | 0.193 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- For focusing at a magnification of -1/40, d8 = 8.16.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
