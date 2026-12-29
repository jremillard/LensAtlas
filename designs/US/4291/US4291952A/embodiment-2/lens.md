# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4291952A/embodiment-2
- source: US4291952A
- example: Embodiment 2, in text.md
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
| 1 | 65.388 | 8.687 | 1.78472 / 25.7 | element 1 |
| 2 | 252.404 | 0.29 | air |  |
| 3 | 41.374 | 12.722 | 1.60311 / 60.7 | element 2 |
| 4 | 673.682 | 2.51 | 1.78472 / 25.7 | element 3 |
| 5 | 28.932 | 25.097 | air |  |
| 6 | -29.214 | 3.185 | 1.72825 / 28.5 | element 4 |
| 7 | -942.808 | 10.811 | 1.8061 / 41 | element 5 |
| 8 | -39.208 | 0.29 | air |  |
| 9 | 475.436 | 6.236 | 1.8061 / 41 | element 6 |
| 10 | -93.919 | 73.062547 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 110.21 | mm | 0.882 | printed | lens table of Embodiment 2 in text.md |
| f_element6 | focal length of element 6 in air |  | 97.769 | mm | 0.782 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 73.063 | mm | 0.292 | printed | lens table of Embodiment 2 in text.md |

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
