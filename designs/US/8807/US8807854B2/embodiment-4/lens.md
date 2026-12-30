# Camera lens, 9 elements, 32 mm, f/1.23

- lens: US8807854B2/embodiment-4
- source: US8807854B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 32
- f_number: 1.23
- half_field_deg: 14.68
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Camera system, interchangeable lens and method
of manufacturing interchangeable lens". It has 9 elements with spherical surfaces only. The focal
length is 32 mm at f/1.23, with a half field of 14.68 degrees. The table gives it focused at
infinity and at one near distance, to a magnification of -0.073.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.68 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d14 | d17 |
|---|---|---|---|
| 1 | infinity | 1.2 | 5.2048 |
| 2 | 440.23 | 3.2351 | 6.8141 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.1646 | 5.5 | 1.59319 / 67.87 | element 1 |
| 2 | 329.7297 | 0.3 | air |  |
| 3 | 22.4968 | 4.3 | 1.59319 / 67.87 | element 2 |
| 4 | 61.9156 | 0.2 | air |  |
| 5 | 21.5844 | 5.1 | 1.816 / 46.62 | element 3 |
| 6 | 21.89 | 1.3 | air |  |
| 7 | 57.603 | 1.3 | 1.6727 / 32.1 | element 4 |
| 8 | 10.5222 | 4.9 | air |  |
| 9 | infinity | 4 | air | stop |
| 10 | -11.2286 | 1.3 | 1.69895 / 30.13 | element 5 |
| 11 | 56.3405 | 4.35 | 1.883 / 40.76 | element 6 |
| 12 | -19.0163 | 0.15 | air |  |
| 13 | 583.7537 | 2.85 | 1.755 / 52.32 | element 7 |
| 14 | -32.8762 | d14 | air |  |
| 15 | 40.5457 | 4.3 | 1.883 / 40.76 | element 8 |
| 16 | -30.1051 | 1.4 | 1.76182 / 26.52 | element 9 |
| 17 | 881.0656 | d17 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 19 | infinity | 4.6 | air |  |
| 20 | infinity | 1.87 | 1.5168 / 64.1 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32 | mm | 0.128 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.63 | mm | 0.0505 | printed | lens table of Embodiment 4 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 0.5 | mm | 0.05 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 14, 17 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 500 mm. The object distance
  from surface 1 follows from it.
