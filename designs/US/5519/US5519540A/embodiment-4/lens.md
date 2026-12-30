# Telephoto lens, 9 elements, 105 mm, f/2.84

- lens: US5519540A/embodiment-4
- source: US5519540A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 105
- f_number: 2.84
- half_field_deg: 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Taking lens for underwater camera". It has 9
elements with spherical surfaces only. The focal length is 105 mm at f/2.84, with a half field of
8.7 degrees. The table gives it focused at infinity and at 2 near distances, to a magnification of
-1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d2 | d8 | d13 |
|---|---|---|---|---|
| 1 | infinity | 45.3697 | 21.0513 | 3.3988 |
| 2 | 209.51 | 27.3999 | 15.0614 | 27.3586 |
| 3 | 132.03 | 3.1559 | 16.3609 | 50.3031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.5168 / 64.1 |  |
| 2 | infinity | d2 | air |  |
| 3 | 79.083 | 5.2 | 1.6935 / 53.7 | element 1 |
| 4 | -469.898 | 0.5 | air |  |
| 5 | 34.439 | 5.8 | 1.717 / 48.1 | element 2 |
| 6 | 89.16 | 1.5 | air |  |
| 7 | 238.015 | 1.8 | 1.69895 / 30 | element 3 |
| 8 | 28.653 | d8 | air |  |
| 9 | -28.174 | 1.8 | 1.62588 / 35.7 | element 4 |
| 10 | -5000 | 7 | 1.78797 / 47.5 | element 5 |
| 11 | -37.123 | 0.5 | air |  |
| 12 | 144.075 | 4.5 | 1.6935 / 53.7 | element 6 |
| 13 | -111.214 | d13 | air |  |
| 14 | -539.646 | 3.5 | 1.74077 / 27.6 | element 7 |
| 15 | -64.266 | 5.8 | air |  |
| 16 | -51.846 | 2 | 1.79668 / 45.4 | element 8 |
| 17 | 43.104 | 9.8 | air |  |
| 18 | 49.665 | 6 | 1.53172 / 49 | element 9 |
| 19 | -247.379 | 42.582413 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105 | mm | 0.42 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.583 | mm | 0.17 | printed | lens table of Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 4 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 2, 8, 13 of the patent change with the object distance. The table gives
  all printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
