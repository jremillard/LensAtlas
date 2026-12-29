# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US4110007A/embodiment-3
- source: US4110007A
- example: Embodiment 3, in text.md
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
- Stop: 16.02 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.395 | 10.04 | 1.8061 / 40.9 | element 1 |
| 2 | 347.58 | 0.23 | air |  |
| 3 | 46.4 | 10.57 | 1.79952 / 42.2 | element 2 |
| 4 | 74.008 | 4.29 | air |  |
| 5 | 89.902 | 2.64 | 1.78472 / 25.7 | element 3 |
| 6 | 29.829 | 32.04 | air |  |
| 7 | -33.705 | 2.2 | 1.76182 / 26.6 | element 4 |
| 8 | -175.86 | 12.77 | 1.757 / 47.9 | element 5 |
| 9 | -56.915 | 0.18 | air |  |
| 10 | -200.42 | 11 | 1.757 / 47.9 | element 6 |
| 11 | -56.252 | 0.23 | air |  |
| 12 | 186.23 | 5.72 | 1.713 / 53.9 | element 7 |
| 13 | -331.12 | 69.711134 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 69.74 | mm | 0.279 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between surfaces r6 and r7. The middle of the space is taken.
