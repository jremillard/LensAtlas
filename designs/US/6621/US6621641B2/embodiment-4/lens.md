# Camera lens, 9 elements, 16.67 mm, f/1.44

- lens: US6621641B2/embodiment-4
- source: US6621641B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.67
- f_number: 1.44
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus-type camera lens". It has
9 elements with spherical surfaces only. The focal length is 16.67 mm at f/1.44, with a half field
of 18.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.23 | 4.99 | 1.80393 / 39.7 | element 1 |
| 2 | 844.76 | 1.1 | air |  |
| 3 | 22.27 | 1.74 | 1.45262 / 68.5 | element 2 |
| 4 | 14.03 | 8.63 | air |  |
| 5 | -35.15 | 2.66 | 1.55339 / 93.8 | element 3 |
| 6 | 14.72 | 21.52 | air |  |
| 7 | infinity | 10.14 | air | stop |
| 8 | 107.85 | 6.99 | 1.53553 / 48.1 | element 4 |
| 9 | -30.71 | 0.68 | air |  |
| 10 | -81.02 | 3.1 | 1.83957 / 43.1 | element 5 |
| 11 | 34.57 | 8.43 | 1.497 / 81.5 | element 6 |
| 12 | -40.02 | 0.33 | air |  |
| 13 | 119.54 | 8.59 | 1.603 / 65.4 | element 7 |
| 14 | -27.04 | 2.75 | 1.84472 / 41.7 | element 8 |
| 15 | -60.74 | 0.23 | air |  |
| 16 | 36.26 | 6.88 | 1.43425 / 95 | element 9 |
| 17 | -80.64 | 0 | air |  |
| 18 | infinity | 33 | 1.60859 / 46.5 |  |
| 19 | infinity | 13.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 6.931044 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.67 | mm | 0.0667 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power |  | 53.13 | mm | 0.213 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
