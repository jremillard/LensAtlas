# Camera lens, 16 elements, 13.3 mm, f/1.2

- lens: US5159493A/embodiment-4
- source: US5159493A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 13.3
- f_number: 1.2
- half_field_deg: 31.6
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type wide angle lens
comprising a fixed group and movable corrective and rear groups". It has 16 elements with spherical
surfaces only. The focal length is 13.3 mm at f/1.2, with a half field of 31.6 degrees. The table
gives it focused at infinity and at one near distance, to a magnification of -0.027.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 6.1 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d6 | d13 | d32 |
|---|---|---|---|---|
| 1 | infinity | 4 | 47.98 | 16.1 |
| 2 | 450 | 5.25 | 46.21 | 16.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.106 | 3.5 | 1.7762 / 49.6 | element 1 |
| 2 | 51.885 | 14.5 | air |  |
| 3 | 314.112 | 10.5 | 1.48915 / 70.2 | element 2 |
| 4 | -123.225 | 0.2 | air |  |
| 5 | 119.817 | 2.4 | 1.82548 / 45.3 | element 3 |
| 6 | 37.299 | d6 | air |  |
| 7 | 37.044 | 16.5 | 1.59667 / 35.3 | element 4 |
| 8 | -198.975 | 0.3 | air |  |
| 9 | 66.664 | 2.1 | 1.88814 / 40.8 | element 5 |
| 10 | 25.949 | 6.5 | air |  |
| 11 | 65.131 | 10.5 | 1.81264 / 25.4 | element 6 |
| 12 | -41.5 | 2.1 | 1.88814 / 40.8 | element 7 |
| 13 | 56.384 | d13 | air |  |
| 14 | -174.913 | 2 | 1.72309 / 49.1 | element 8 |
| 15 | 37.755 | 11 | 1.7231 / 29.5 | element 9 |
| 16 | 271.341 | 12.2 | air |  |
| 17 | -133.844 | 3.1 | 1.81264 / 25.4 | element 10 |
| 18 | 103.876 | 25 | 1.5343 / 48.9 | element 11 |
| 19 | -66.92 | 3.5 | air |  |
| 20 | -583.432 | 6.7 | 1.48915 / 70.2 | element 12 |
| 21 | -175.412 | 0.3 | air |  |
| 22 | 89.254 | 12.2 | 1.49845 / 81.6 | element 13 |
| 23 | -129.836 | 0.3 | air |  |
| 24 | 82.896 | 2.9 | 1.83931 / 37.2 | element 14 |
| 25 | 45.162 | 2.4 | air |  |
| 26 | 48.245 | 13.5 | 1.49845 / 81.6 | element 15 |
| 27 | -317.163 | 0.2 | air |  |
| 28 | 73.299 | 9 | 1.49845 / 81.6 | element 16 |
| 29 | -4153.7 | 2 | air |  |
| 30 | infinity | 50.5 | 1.69979 / 55.4 |  |
| 31 | infinity | 18.5 | 1.51872 / 64 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.3 | mm | 0.0532 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 59.98 | mm | 0.24 | printed | lens table of Embodiment 4 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 16.63 | mm | 0.067 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 6, 13 of the patent change with the object distance. The table gives all
  printed settings.
- Stop: the patent only says that it lies between the ninth and the tenth lens.
