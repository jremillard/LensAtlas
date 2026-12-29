# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4291952A/embodiment-1
- source: US4291952A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Gauss type lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 12.5485 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.093 | 8.687 | 1.80518 / 25.4 | element 1 |
| 2 | 236.829 | 0.309 | air |  |
| 3 | 41.108 | 12.336 | 1.58913 / 61.1 | element 2 |
| 4 | 814.577 | 2.51 | 1.78472 / 25.7 | element 3 |
| 5 | 29.03 | 25.097 | air |  |
| 6 | -29.731 | 2.51 | 1.76182 / 26.6 | element 4 |
| 7 | 944.518 | 11.1 | 1.834 / 37.2 | element 5 |
| 8 | -39.351 | 0.29 | air |  |
| 9 | 467.767 | 6.178 | 1.834 / 37.2 | element 6 |
| 10 | -99.895 | 72.877172 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 106.742 | mm | 0.854 | printed | lens table of Embodiment 1 in text.md |
| f_element6 | focal length of element 6 in air |  | 99.191 | mm | 0.794 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.877 | mm | 0.292 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 46 degrees for the lenses of this invention, not for
  this table alone.
- Stop: as in every Gauss type lens it is between the two hollow surfaces. The middle of the space
  is taken.
