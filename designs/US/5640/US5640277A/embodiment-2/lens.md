# Camera lens, 10 elements, 85 mm, f/1.43

- lens: US5640277A/embodiment-2
- source: US5640277A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large aperture medium telephoto lens system". It
has 10 elements with spherical surfaces only. The focal length is 85 mm at f/1.43. The table gives
it focused at infinity and at one near distance, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d18 |
|---|---|---|---|
| 1 | infinity | 17.7992 | 1.1997 |
| 2 | 837.59 | 7.4554 | 11.5435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.1305 | 4.6 | 1.603 / 65.42 | element 1 |
| 2 | 142.2969 | 0.1 | air |  |
| 3 | 50.1028 | 9.6 | 1.59319 / 67.87 | element 2 |
| 4 | 180.9466 | 0.1 | air |  |
| 5 | 43.2464 | 7 | 1.79631 / 40.9 | element 3 |
| 6 | 50.6525 | 4 | air |  |
| 7 | 85.0525 | 2.4 | 1.71736 / 29.46 | element 4 |
| 8 | 29.0685 | d8 | air |  |
| 9 | 39.2512 | 4.8 | 1.80454 / 39.61 | element 5 |
| 10 | 198.2455 | 2.5 | air |  |
| 11 | -126.0081 | 2 | 1.6727 / 32.17 | element 6 |
| 12 | 36.9324 | 4 | air |  |
| 13 | infinity | 4 | air | stop |
| 14 | -36.6878 | 1.8 | 1.68893 / 31.08 | element 7 |
| 15 | 158.8503 | 8 | 1.86994 / 39.82 | element 8 |
| 16 | -46.1165 | 0.1 | air |  |
| 17 | 84.9089 | 4 | 1.78797 / 47.47 | element 9 |
| 18 | -151.1095 | d18 | air |  |
| 19 | -177.6658 | 2 | 1.7481 / 52.3 | element 10 |
| 20 | -150.9493 | 38.1199 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.12 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 18 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
