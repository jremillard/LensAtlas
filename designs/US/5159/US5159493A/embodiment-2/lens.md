# Camera lens, 18 elements, 9.7 mm, f/1.2

- lens: US5159493A/embodiment-2
- source: US5159493A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.7
- f_number: 1.2
- half_field_deg: 40.1
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type wide angle lens
comprising a fixed group and movable corrective and rear groups". It has 18 elements with spherical
surfaces only. The focal length is 9.7 mm at f/1.2, with a half field of 40.1 degrees. The table
gives it focused at infinity and at one near distance, to a magnification of -0.019.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 7.8 behind surface 18, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d15 | d35 |
|---|---|---|---|---|
| 1 | infinity | 3.26 | 66.8 | 16 |
| 2 | 450 | 7.16 | 62.28 | 16.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.909 | 3.5 | 1.7762 / 49.6 | element 1 |
| 2 | 67.342 | 14.5 | air |  |
| 3 | 195.911 | 12.2 | 1.51825 / 64.1 | element 2 |
| 4 | -315.719 | 0.2 | air |  |
| 5 | 92.159 | 2.4 | 1.88814 / 40.8 | element 3 |
| 6 | 43.992 | 8.7 | air |  |
| 7 | 101.956 | 2.3 | 1.82548 / 45.3 | element 4 |
| 8 | 61.819 | d8 | air |  |
| 9 | 45.618 | 12 | 1.63509 / 35.8 | element 5 |
| 10 | -314.075 | 0.3 | air |  |
| 11 | 83.874 | 2.1 | 1.88814 / 40.8 | element 6 |
| 12 | 29.637 | 6.5 | air |  |
| 13 | 104.71 | 10.5 | 1.81264 / 25.4 | element 7 |
| 14 | -36.407 | 2.1 | 1.88814 / 40.8 | element 8 |
| 15 | 63.906 | d15 | air |  |
| 16 | -1305.9 | 2 | 1.72309 / 49.1 | element 9 |
| 17 | 26.669 | 11 | 1.7231 / 29.5 | element 10 |
| 18 | -244.808 | 15.6 | air |  |
| 19 | -34.922 | 5.7 | 1.88814 / 40.8 | element 11 |
| 20 | -934.482 | 0.8 | air |  |
| 21 | 461.757 | 9.5 | 1.49845 / 81.6 | element 12 |
| 22 | -46.269 | 0.2 | air |  |
| 23 | -820.558 | 8.8 | 1.49845 / 81.6 | element 13 |
| 24 | -67.528 | 0.2 | air |  |
| 25 | 7538.9 | 2.2 | 1.85649 / 32.3 | element 14 |
| 26 | 88.227 | 11 | 1.48915 / 70.2 | element 15 |
| 27 | -88.224 | 0.2 | air |  |
| 28 | 114.166 | 2.3 | 1.85649 / 32.3 | element 16 |
| 29 | 56.804 | 11.8 | 1.48915 / 70.2 | element 17 |
| 30 | -145.041 | 0.2 | air |  |
| 31 | 62.986 | 10.7 | 1.71615 / 53.9 | element 18 |
| 32 | -518.147 | 2 | air |  |
| 33 | infinity | 50.5 | 1.69979 / 55.4 |  |
| 34 | infinity | 18.5 | 1.51872 / 64 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 59.91 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 16.62 | mm | 0.066 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 15 of the patent change with the object distance. The table gives all
  printed settings.
- Stop: the patent only says that it lies between the tenth and the eleventh lens.
