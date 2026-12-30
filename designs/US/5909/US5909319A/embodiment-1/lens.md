# Telephoto lens, 16 elements, 180 mm, f/4

- lens: US5909319A/embodiment-1
- source: US5909319A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 16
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
16 elements with spherical surfaces only. The focal length is 180 mm at f/4, with a half field of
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

| position | object distance | d8 | d11 | d15 |
|---|---|---|---|---|
| 1 | infinity | 6.128 | 3.4536 | 40.4919 |
| 2 | 431.7921 | 14.5541 | 11.8796 | 23.6399 |
| 3 | 241.9518 | 35.1934 | 3.4536 | 11.4266 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.868 | 2.25 | 1.80454 / 39.6 | element 1 |
| 2 | 77.049 | 6.3 | 1.49782 / 82.6 | element 2 |
| 3 | -182 | 0.25 | air |  |
| 4 | 64.98 | 5.4 | 1.49782 / 82.6 | element 3 |
| 5 | 293.751 | 5.85 | air |  |
| 6 | 71.6 | 2.8 | 1.79631 / 40.9 | element 4 |
| 7 | 35.73 | 7.9 | 1.603 / 65.5 | element 5 |
| 8 | -16111.269 | d8 | air |  |
| 9 | 227.315 | 1.8 | 1.62041 / 60.3 | element 6 |
| 10 | 28.26 | 4.5 | 1.80411 / 46.4 | element 7 |
| 11 | 59.151 | d11 | air |  |
| 12 | -113.4 | 1.35 | 1.80411 / 46.4 | element 8 |
| 13 | 125 | 3.95 | 1.79504 / 28.6 | element 9 |
| 14 | -59.4 | 1.55 | 1.64 / 60 | element 10 |
| 15 | 44.459 | d15 | air |  |
| 16 | 773.484 | 1.8 | 1.72825 / 28.3 | element 11 |
| 17 | 77.188 | 5.5 | 1.62041 / 60.3 | element 12 |
| 18 | -53.662 | 31.1 | air |  |
| 19 | -70 | 2.3 | 1.744 / 45.1 | element 13 |
| 20 | -296.726 | 2.3 | air |  |
| 21 | 77.368 | 2.5 | 1.50137 / 56.5 | element 14 |
| 22 | 49.882 | 6.2 | air |  |
| 23 | 58.677 | 6 | 1.54739 / 53.6 | element 15 |
| 24 | -87.17 | 1.8 | air |  |
| 25 | -100 | 2 | 1.54814 / 45.9 | element 16 |
| 26 | 506.86 | 53.152087 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 1 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 53.1521 | mm | 0.21 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 1 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 53.1521 | mm | 0.21 | printed | lens table of Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The spaces after surface 8, 11, 15 of the patent change with the object distance. The table gives
  all printed settings.
