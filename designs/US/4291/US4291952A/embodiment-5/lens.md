# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4291952A/embodiment-5
- source: US4291952A
- example: Embodiment 5, in text.md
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
- Stop: 12.695 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.607 | 7.436 | 1.78472 / 25.7 | element 1 |
| 2 | 235.144 | 0.424 | air |  |
| 3 | 43.088 | 12.714 | 1.651 / 56.2 | element 2 |
| 4 | 426.19 | 3.275 | 1.78472 / 25.7 | element 3 |
| 5 | 30.39 | 25.39 | air |  |
| 6 | -30.236 | 3.468 | 1.72151 / 29.2 | element 4 |
| 7 | -315.462 | 11.558 | 1.81554 / 44.5 | element 5 |
| 8 | -41.358 | 0.193 | air |  |
| 9 | 373.982 | 6.03 | 1.81554 / 44.5 | element 6 |
| 10 | -105.51 | 72.454272 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 123.561 | mm | 0.988 | printed | lens table of Embodiment 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 101.479 | mm | 0.812 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.454 | mm | 0.29 | printed | lens table of Embodiment 5 in text.md |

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
