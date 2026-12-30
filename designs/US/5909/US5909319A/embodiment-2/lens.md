# Telephoto lens, 17 elements, 180 mm, f/4

- lens: US5909319A/embodiment-2
- source: US5909319A
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 180
- f_number: 4
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Long focal length macrolens system". It has
17 elements with spherical surfaces only. The focal length is 180 mm at f/4, with a half field of
6.85 degrees. The table gives it focused at infinity and at 2 near distances, to a magnification of
-1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d12 | d16 |
|---|---|---|---|---|
| 1 | infinity | 6.2309 | 3.3368 | 40.421 |
| 2 | 431.7529 | 14.6676 | 11.7735 | 23.5476 |
| 3 | 241.791 | 35.3034 | 3.3368 | 11.3485 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.868 | 2.25 | 1.80454 / 39.6 | element 1 |
| 2 | 76.3 | 6.3 | 1.49782 / 82.6 | element 2 |
| 3 | -182 | 0.25 | air |  |
| 4 | 65.3 | 5.4 | 1.49782 / 82.6 | element 3 |
| 5 | 293.751 | 5.85 | air |  |
| 6 | 71.9 | 2.8 | 1.79631 / 40.9 | element 4 |
| 7 | 36 | 7.9 | 1.603 / 65.5 | element 5 |
| 8 | -4542.586 | d8 | air |  |
| 9 | 227.315 | 1.6 | 1.6228 / 57 | element 6 |
| 10 | 28.26 | 2.5 | 1.80411 / 46.4 | element 7 |
| 11 | 38 | 2.3 | 1.80454 / 39.6 | element 8 |
| 12 | 59.148 | d12 | air |  |
| 13 | -113.4 | 1.35 | 1.80411 / 46.4 | element 9 |
| 14 | 140 | 4.3 | 1.79504 / 28.6 | element 10 |
| 15 | -59.4 | 1.55 | 1.64 / 60 | element 11 |
| 16 | 44.484 | d16 | air |  |
| 17 | 884.167 | 1.8 | 1.72825 / 28.3 | element 12 |
| 18 | 77 | 5.5 | 1.62041 / 60.3 | element 13 |
| 19 | -53.636 | 31.1 | air |  |
| 20 | -68 | 2.3 | 1.744 / 45.1 | element 14 |
| 21 | -311.579 | 2.3 | air |  |
| 22 | 81.506 | 2.5 | 1.50137 / 56.5 | element 15 |
| 23 | 49.879 | 6.2 | air |  |
| 24 | 58 | 6 | 1.54739 / 53.6 | element 16 |
| 25 | -84.841 | 1.8 | air |  |
| 26 | -100 | 2 | 1.54814 / 45.9 | element 17 |
| 27 | 2016 | 54.380923 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 2 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 54.3809 | mm | 0.22 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 2 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 54.3809 | mm | 0.22 | printed | lens table of Embodiment 2 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 8, 12, 16 of the patent change with the object distance. The table gives
  all printed settings.
