# Telephoto lens, 15 elements, 200 mm, f/4

- lens: US5909319A/embodiment-4
- source: US5909319A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Long focal length macrolens system". It has
15 elements with spherical surfaces only. The focal length is 200 mm at f/4, with a half field of
6.15 degrees. The table gives it focused at infinity and at 2 near distances, to a magnification of
-1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d12 | d16 |
|---|---|---|---|---|
| 1 | infinity | 6.6619 | 3.8799 | 44.9805 |
| 2 | 479.3032 | 16.026 | 13.244 | 26.2523 |
| 3 | 268.4425 | 39.0502 | 3.8799 | 12.5922 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.742 | 2.5 | 1.80454 / 39.6 | element 1 |
| 2 | 85.61 | 7 | 1.49782 / 82.6 | element 2 |
| 3 | -198 | 0.3 | air |  |
| 4 | 72.2 | 6 | 1.49782 / 82.6 | element 3 |
| 5 | 326.39 | 6.5 | air |  |
| 6 | 79 | 3.1 | 1.79631 / 40.9 | element 4 |
| 7 | 39.7 | 8.8 | 1.603 / 65.5 | element 5 |
| 8 | 5606.865 | d8 | air |  |
| 9 | 251.151 | 1.8 | 1.6172 / 54 | element 6 |
| 10 | 31.457 | 2.8 | 1.80411 / 46.4 | element 7 |
| 11 | 37 | 2.5 | 1.80454 / 39.6 | element 8 |
| 12 | 65.099 | d12 | air |  |
| 13 | -125 | 1.5 | 1.80411 / 46.4 | element 9 |
| 14 | 166 | 4.4 | 1.79504 / 28.6 | element 10 |
| 15 | -66 | 1.7 | 1.64 / 60 | element 11 |
| 16 | 49.557 | d16 | air |  |
| 17 | 1040.563 | 2 | 1.68893 / 31.2 | element 12 |
| 18 | 66.1 | 6 | 1.62041 / 60.3 | element 13 |
| 19 | -60.023 | 46.5 | air |  |
| 20 | -67.7 | 2.5 | 1.76684 / 46.8 | element 14 |
| 21 | 6038.104 | 0.4 | air |  |
| 22 | 114.602 | 5 | 1.54814 / 45.9 | element 15 |
| 23 | -146.457 | 56.4492 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 4 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 56.4492 | mm | 0.23 | printed | lens table of Embodiment 4 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 4 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 56.4492 | mm | 0.23 | printed | lens table of Embodiment 4 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 8, 12, 16 of the patent change with the object distance. The table gives
  all printed settings.
