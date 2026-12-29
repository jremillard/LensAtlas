# Wide-angle lens, 9 elements, 1.49 to 2.94 mm, f/6.7 to 17.6

- lens: US6252723B1/embodiment-1
- source: US6252723B1
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.49 to 2.94
- f_number: 6.7 to 17.6
- half_field_deg: 56.5 to 17.85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Objective optical system". It has 9
elements with spherical surfaces only. The focal length is 1.49 to 2.94 mm at f/6.7 to 17.6, with a
half field of 56.5 to 17.85 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

| position | focal length | F-number | half field (deg) | object distance | d12 | d14 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1.49 | 6.7 | 56.5 | 14 | 0.35 | 2.54649 | -0.048049 |
| 2 | 2.94 | 17.6 | 17.85 | 2.5 | 2.39649 | 0.5 | 0.027224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.883 / 40.78 | element 1 |
| 2 | 0.9925 | 0.6239 | air |  |
| 3 | infinity | 0.62 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | infinity | 0.3 | 1.84666 / 23.78 | element 2 |
| 8 | 2.252 | 0.7 | 1.51742 / 52.43 | element 3 |
| 9 | -2.252 | 0.05 | air |  |
| 10 | 4.0594 | 1.0635 | 1.60342 / 38.03 | element 4 |
| 11 | -2.5841 | 0.05 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -3.5618 | 0.35 | 1.883 / 40.76 | element 5 |
| 14 | 3.5618 | d14 | air |  |
| 15 | -42.9033 | 0.742 | 1.72916 / 54.68 | element 6 |
| 16 | -3.9283 | 0.05 | air |  |
| 17 | 3.9283 | 0.742 | 1.72916 / 54.68 | element 7 |
| 18 | 42.9033 | 0.5016 | air |  |
| 19 | -6.1532 | 0.3 | 1.84666 / 23.78 | element 8 |
| 20 | 6.1532 | 0.866 | 1.741 / 52.64 | element 9 |
| 21 | -9.199 | 3.9444 | air |  |
| 22 | infinity | 2.8 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.49 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 2.94 | mm | 0.0118 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | position 1, 56.5 deg | 1.205 | mm | 0.024100000000000003 | printed | lens table of Embodiment 1 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, 17.85 deg | 1.205 | mm | 0.024100000000000003 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints an image height of 1.205 mm for both positions.
