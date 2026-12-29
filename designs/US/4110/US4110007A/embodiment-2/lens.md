# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US4110007A/embodiment-2
- source: US4110007A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture photographic lens
system". It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.2, with a
half field of 21.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 16.8 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.13 | 10.02 | 1.8061 / 40.9 | element 1 |
| 2 | 505.8 | 0.23 | air |  |
| 3 | 47.93 | 10.41 | 1.8061 / 40.9 | element 2 |
| 4 | 86.568 | 7.04 | air |  |
| 5 | 100.7 | 1.67 | 1.78472 / 25.7 | element 3 |
| 6 | 31.219 | 33.6 | air |  |
| 7 | -34.639 | 2.2 | 1.7847 / 26.2 | element 4 |
| 8 | 892.91 | 12.67 | 1.79952 / 42.2 | element 5 |
| 9 | -61.002 | 0.18 | air |  |
| 10 | -171.01 | 10.35 | 1.7859 / 44.1 | element 6 |
| 11 | -56.848 | 0.23 | air |  |
| 12 | 183.26 | 6.16 | 1.8061 / 40.9 | element 7 |
| 13 | -318.98 | 69.729861 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 69.68 | mm | 0.279 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between surfaces r6 and r7. The middle of the space is taken.
