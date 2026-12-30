# Camera lens, 7 elements, 147 mm, f/2.9

- lens: US6313955B1/embodiment-1
- source: US6313955B1
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 147
- f_number: 2.9
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear-focusing telephoto lens
system". It has 7 elements with spherical surfaces only. The focal length is 147 mm at f/2.9, with a
half field of 13.2 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d15 |
|---|---|---|---|
| 1 | infinity | 28.65 | 77.020589 |
| 2 | 5894.5 | 23.46 | 82.200589 |
| 3 | 1035.6 | 1.2 | 104.460589 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.699 | 9.24 | 1.72916 / 54.7 | element 1 |
| 2 | 347.419 | 0.2 | air |  |
| 3 | 49.145 | 6.31 | 1.618 / 63.4 | element 2 |
| 4 | 75.376 | 6.16 | air |  |
| 5 | 212.17 | 3 | 1.6668 / 33 | element 3 |
| 6 | 34.71 | 8.02 | air |  |
| 7 | infinity | d7 | air | stop in the patent, stop |
| 8 | 62.065 | 3.93 | 1.804 / 46.6 | 7 in the patent, element 4 |
| 9 | 283.42 | 1.23 | air | 8 in the patent |
| 10 | -159.424 | 2.5 | 1.64769 / 33.8 | 9 in the patent, element 5 |
| 11 | 62.995 | 4.18 | air | 10 in the patent |
| 12 | -59.068 | 3.18 | 1.84666 / 23.8 | 11 in the patent, element 6 |
| 13 | -72.798 | 6.13 | air | 12 in the patent |
| 14 | 444.298 | 5.09 | 1.834 / 37.2 | 13 in the patent, element 7 |
| 15 | -86.179 | d15 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 147 | mm | 0.588 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 77.08 | mm | 0.308 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0006 | printed | lens table of Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -0.147 |  | 0.0015 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
