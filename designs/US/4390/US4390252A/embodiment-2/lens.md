# Camera lens, 7 elements, 100 mm, f/2.2

- lens: US4390252A/embodiment-2
- source: US4390252A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.2
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Gauss type photographic lens". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/2.2, with a half field of 13
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 12.815 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.25 | 5.5 | 1.7481 / 52.3 | element 1 |
| 2 | 165 | 0.13 | air |  |
| 3 | 37.25 | 12.5 | 1.67025 / 57.5 | element 2 |
| 4 | 625 | 7.25 | 1.61293 / 36.9 | element 3 |
| 5 | 23 | 25.63 | air |  |
| 6 | -28.85 | 1.25 | 1.75692 / 31.7 | element 4 |
| 7 | 312.5 | 8.25 | 1.744 / 44.9 | element 5 |
| 8 | -39 | 10 | air |  |
| 9 | 275 | 5 | 1.79668 / 45.4 | element 6 |
| 10 | -112.5 | 0.25 | air |  |
| 11 | -125 | 3.75 | 1.744 / 44.9 | element 7 |
| 12 | -80.52 | 47.827989 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 47.83 | mm | 0.191 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- For focusing at a magnification of -1/40, d8 = 7.18.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
