# Camera lens, 6 elements, 100 mm, f/2.88

- lens: US5243468A/embodiment-1
- source: US5243468A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide angle objective lens". It has 6 elements
with spherical surfaces only. The focal length is 100 mm at f/2.88, with a half field of 31.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.671 | 9.14 | 1.805 / 41 | element 1 |
| 2 | 57.105 | 4 | air |  |
| 3 | -130.7 | 2.86 | 1.69911 / 27.8 | element 2 |
| 4 | 57.143 | 10 | 1.84042 / 43.3 | element 3 |
| 5 | -133.667 | 12 | air |  |
| 6 | -39.29 | 2.86 | 1.59507 / 35.5 | element 4 |
| 7 | 114.917 | 10.14 | 1.80218 / 44.7 | element 5 |
| 8 | -42.384 | 8.57 | air |  |
| 9 | -25.63 | 4.57 | 1.5168 / 64.1 | element 6 |
| 10 | -39.674 | 57.48 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the second and the third lens component.
