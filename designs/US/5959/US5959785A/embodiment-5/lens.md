# Camera lens, 6 elements, 54.8 mm, f/4.5

- lens: US5959785A/embodiment-5
- source: US5959785A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.8
- f_number: 4.5
- half_field_deg: 17.7
- magnification: -0.189
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Achromatic lens system
including a diffraction lens". It has 6 elements with spherical surfaces only. The focal length is
54.8 mm at f/4.5, with a half field of 17.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 309.92 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.339 | 4.5 | 1.81077 / 40.7 | element 1 |
| 2 | 66.781 | 3.75 | air |  |
| 3 | 16.249 | 4.5 | 1.69974 / 56.2 | element 2 |
| 4 | 42.532 | 0.48 | air |  |
| 5 | 37.665 | 1.31 | 1.67158 / 32.8 | element 3 |
| 6 | 11.084 | 5.66 | air |  |
| 7 | -572.368 | 1 | air |  |
| 8 | infinity | 1.8 | air |  |
| 9 | infinity | 7.26 | air | stop in the patent, stop |
| 10 | -11.696 | 1 | 1.72311 / 29.3 | 9 in the patent, element 4 |
| 11 | -23.117 | 1.06 | air | 10 in the patent |
| 12 | -29.681 | 3.14 | 1.71677 / 42.9 | 11 in the patent, element 5 |
| 13 | -14.862 | 1.82 | air | 12 in the patent |
| 14 | -291.869 | 3.39 | 1.73234 / 54.4 | 13 in the patent, element 6 |
| 15 | -38.846 | 41.4755 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.8 | mm | 0.219 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
