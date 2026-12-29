# Wide-angle lens, 9 elements, 1.49 mm, f/6.7

- lens: US6252723B1/embodiment-1
- source: US6252723B1
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.49
- f_number: 6.7
- half_field_deg: 56.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Objective optical system". It has 9
elements with spherical surfaces only. The focal length is 1.49 mm at f/6.7, with a half field of
56.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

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
| 12 | infinity | 0.35 | air | stop |
| 13 | -3.5618 | 0.35 | 1.883 / 40.76 | element 5 |
| 14 | 3.5618 | 2.54649 | air |  |
| 15 | -42.9033 | 0.742 | 1.72916 / 54.68 | element 6 |
| 16 | -3.9283 | 0.05 | air |  |
| 17 | 3.9283 | 0.742 | 1.72916 / 54.68 | element 7 |
| 18 | 42.9033 | 0.5016 | air |  |
| 19 | -6.1532 | 0.3 | 1.84666 / 23.78 | element 8 |
| 20 | 6.1532 | 0.866 | 1.741 / 52.64 | element 9 |
| 21 | -9.199 | 3.9444 | air |  |
| 22 | infinity | 2.8 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 24 | infinity | -0.195161 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.49 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 56.5 deg | 1.205 | mm | 0.0241 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
