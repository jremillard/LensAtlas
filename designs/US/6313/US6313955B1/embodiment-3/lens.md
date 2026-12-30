# Camera lens, 6 elements, 146.93 mm, f/2.9

- lens: US6313955B1/embodiment-3
- source: US6313955B1
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 146.93
- f_number: 2.9
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear-focusing telephoto lens
system". It has 6 elements with spherical surfaces only. The focal length is 146.93 mm at f/2.9,
with a half field of 13.3 degrees. The table gives it focused at infinity and at 2 near distances,
to a magnification of -0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d13 |
|---|---|---|---|
| 1 | infinity | 28.93 | 79.403591 |
| 2 | 5802.8 | 23.72 | 84.733591 |
| 3 | 1035.2 | 1.2 | 107.123591 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.387 | 10.08 | 1.72916 / 54.7 | element 1 |
| 2 | 298 | 0.24 | air |  |
| 3 | 45.946 | 5.51 | 1.618 / 63.4 | element 2 |
| 4 | 70.508 | 5.09 | air |  |
| 5 | 229.782 | 3 | 1.64769 / 33.8 | element 3 |
| 6 | 31.12 | 10.08 | air |  |
| 7 | infinity | d7 | air | stop in the patent, stop |
| 8 | 228.837 | 5.04 | 1.804 / 46.6 | 7 in the patent, element 4 |
| 9 | -317.405 | 2.39 | air | 8 in the patent |
| 10 | -50.887 | 2 | 1.69895 / 30.1 | 9 in the patent, element 5 |
| 11 | 256.227 | 6.22 | air | 10 in the patent |
| 12 | 564.33 | 6.59 | 1.834 / 37.2 | 11 in the patent, element 6 |
| 13 | -60.462 | d13 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 146.93 | mm | 0.588 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 79.4 | mm | 0.318 | printed | lens table of Embodiment 3 in text.md |
| magnification_2 | magnification | position 2 | -0.025 |  | 0.0006 | printed | lens table of Embodiment 3 in text.md |
| magnification_3 | magnification | position 3 | -0.146 |  | 0.0015 | printed | lens table of Embodiment 3 in text.md |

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
