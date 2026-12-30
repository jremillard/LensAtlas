# Camera lens, 9 elements, 56.07 mm, f/1.5

- lens: US7808723B2/embodiment-2
- source: US7808723B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 56.07
- f_number: 1.5
- half_field_deg: 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Photographic lens system and electronic imaging
device using the same". It has 9 elements with spherical surfaces only. The focal length is 56.07 mm
at f/1.5, with a half field of 14.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 6.76 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.4 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d15 |
|---|---|---|
| 1 | infinity | 1 |
| 2 | 346.36 | 13.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.569 | 4.32 | 1.7725 / 49.6 | element 1 |
| 2 | 550.208 | 0.1 | air |  |
| 3 | 29.28 | 5.74 | 1.8061 / 40.9 | element 2 |
| 4 | 56.32 | 3.22 | air |  |
| 5 | 66.392 | 1.41 | 1.69895 / 30.1 | element 3 |
| 6 | 19.998 | 8.35 | air |  |
| 7 | -150 | 2 | 1.58144 / 40.7 | element 4 |
| 8 | infinity | 5.44 | air |  |
| 9 | -20.096 | 1.35 | 1.76182 / 26.5 | element 5 |
| 10 | 65.043 | 8.85 | 1.834 / 37.2 | element 6 |
| 11 | -29.563 | 0.1 | air |  |
| 12 | -332.532 | 3.55 | 1.7859 / 44.2 | element 7 |
| 13 | -65.707 | 0.1 | air |  |
| 14 | 115.451 | 3.46 | 1.7725 / 49.6 | element 8 |
| 15 | -385.834 | d15 | air |  |
| 16 | infinity | 3 | 1.48749 / 70.2 | element 9 |
| 17 | -170.312 | 37.39 | air |  |
| 18 | infinity | 2 | 1.51633 / 64.1 |  |
| 19 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.07 | mm | 0.224 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.173 |  | 0.0017 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space after surface 15 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- Surfaces 18 and 19 are a plane plate of 2.00. The patent prints no glass for it. This file takes
  1.51633 / 64.1 (BK7 type): with it the image falls at the printed fB = 0.0. In air it would be
  missed by 0.68 mm.
