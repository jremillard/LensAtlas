# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US4110007A/embodiment-5
- source: US4110007A
- example: Embodiment 5, in text.md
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
- Stop: 16.96 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.544 | 10.07 | 1.8061 / 40.9 | element 1 |
| 2 | 466.11 | 0.23 | air |  |
| 3 | 50.932 | 10.62 | 1.8061 / 40.9 | element 2 |
| 4 | 84.051 | 2.56 | air |  |
| 5 | 121.96 | 4.97 | 1.7552 / 27.5 | element 3 |
| 6 | 32.96 | 33.92 | air |  |
| 7 | -35.428 | 2.2 | 1.78472 / 25.7 | element 4 |
| 8 | infinity | 12.68 | 1.734 / 51.5 | element 5 |
| 9 | -61.485 | 0.18 | air |  |
| 10 | -139.14 | 10.31 | 1.79952 / 42.2 | element 6 |
| 11 | -55.914 | 0.23 | air |  |
| 12 | 168.51 | 6.17 | 1.7859 / 44.1 | element 7 |
| 13 | -265.03 | 69.684825 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 69.71 | mm | 0.279 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between surfaces r6 and r7. The middle of the space is taken.
