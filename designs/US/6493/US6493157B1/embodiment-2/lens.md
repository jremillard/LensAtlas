# Camera lens, 8 elements, 4.74 mm, f/2.8

- lens: US6493157B1/embodiment-2
- source: US6493157B1
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image-capturing lens". It has 8
elements with spherical surfaces only. The focal length is 4.74 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.7106 | 5.2 | 1.833954 / 37.2 | element 1 |
| 2 | 49.4265 | 0.2 | air |  |
| 3 | 10.2466 | 2.21 | 1.696775 / 55.5 | element 2 |
| 4 | 5.2606 | 2.25 | air |  |
| 5 | 67.0899 | 1.2 | 1.785864 / 44.2 | element 3 |
| 6 | 5.6246 | 2.3 | air |  |
| 7 | -43.9635 | 4.35 | 1.846587 / 23.8 | element 4 |
| 8 | -14.3713 | 3.94 | air |  |
| 9 | infinity | 1.2 | air | stop |
| 10 | 7.2097 | 3.09 | 1.743966 / 44.8 | element 5 |
| 11 | -7.2097 | 1.2 | 1.846587 / 23.8 | element 6 |
| 12 | 6.799 | 0.65 | air |  |
| 13 | 42.4006 | 2.8 | 1.772469 / 49.6 | element 7 |
| 14 | -10.3563 | 0.2 | air |  |
| 15 | 8.6182 | 3.1 | 1.804359 / 39.6 | element 8 |
| 16 | -129.739 | 2 | air |  |
| 17 | infinity | 2.45 | 1.516314 / 64.1 |  |
| 18 | infinity | 1.99 | air |  |
| 19 | infinity | -0.098641 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 36.2 | mm | 0.29 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
