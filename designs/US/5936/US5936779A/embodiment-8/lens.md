# Camera lens, 11 elements, 45.003 mm, f/2.83

- lens: US5936779A/embodiment-8
- source: US5936779A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 45.003
- f_number: 2.83
- half_field_deg: 14.05
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Lens system". It has 11 elements with
spherical surfaces only. The focal length is 45.003 mm at f/2.83, with a half field of 14.05
degrees. The table gives it focused at infinity and at 4 near distances, to a magnification of
-0.19.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.055 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d18 |
|---|---|---|
| 1 | infinity | 9.847 |
| 2 | 4493.69 | 11.171 |
| 3 | 1345 | 14.235 |
| 4 | 440 | 22.939 |
| 5 | 220 | 35.128 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.2609 | 6.668 | 1.71615 / 53.84 | element 1 |
| 2 | -270.1164 | 0.45 | air |  |
| 3 | 24.483 | 4.203 | 1.48915 / 70.2 | element 2 |
| 4 | 16.9214 | 8.71 | air |  |
| 5 | -36.8548 | 2.6 | 1.67158 / 33.04 | element 3 |
| 6 | 30.3056 | 2.727 | air |  |
| 7 | -146.8179 | 6 | 1.48915 / 70.2 | element 4 |
| 8 | 30.1775 | 3.8 | 1.85504 / 23.78 | element 5 |
| 9 | infinity | 4.959 | air |  |
| 10 | infinity | 8.319 | air | stop |
| 11 | -153.2146 | 8 | 1.48915 / 70.2 | element 6 |
| 12 | -19.4714 | 2.45 | 1.63004 / 35.7 | element 7 |
| 13 | -39.1233 | 10.939 | air |  |
| 14 | -107.1179 | 2.7 | 1.80922 / 39.58 | element 8 |
| 15 | 52.5152 | 5.799 | 1.48915 / 70.2 | element 9 |
| 16 | -52.5152 | 5.31 | air |  |
| 17 | 104.4296 | 8.033 | 1.49845 / 81.61 | element 10 |
| 18 | -46.7552 | d18 | air |  |
| 19 | 70.4321 | 4.499 | 1.48915 / 70.2 | element 11 |
| 20 | infinity | 8 | air |  |
| 21 | infinity | 19 | 1.51825 / 64.15 |  |
| 22 | infinity | 6.38 | air |  |
| 23 | infinity | 50 | 1.71615 / 53.84 |  |
| 24 | infinity | 1.099769 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.003 | mm | 0.18 | printed | lens table of Embodiment 8 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 1.09977 | mm | 0.05 | printed | lens table of Embodiment 8 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 1.09977 | mm | 0.05 | printed | lens table of Embodiment 8 in text.md |
| image_4 | paraxial image behind the last surface | position 4 | 1.09977 | mm | 0.05 | printed | lens table of Embodiment 8 in text.md |
| image_5 | paraxial image behind the last surface | position 5 | 1.09977 | mm | 0.05 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 18 of the patent changes with the object distance. The table gives all
  printed settings.
