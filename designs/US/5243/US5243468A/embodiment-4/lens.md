# Camera lens, 6 elements, 100 mm, f/2.88

- lens: US5243468A/embodiment-4
- source: US5243468A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide angle objective lens". It has 6 elements
with spherical surfaces only. The focal length is 100 mm at f/2.88, with a half field of 31.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.43 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.987 | 9.71 | 1.7481 / 52.3 | element 1 |
| 2 | 56.507 | 4 | air |  |
| 3 | -125.799 | 2.86 | 1.6727 / 32.2 | element 2 |
| 4 | 43.591 | 9.43 | 1.84042 / 43.3 | element 3 |
| 5 | -140.097 | 10.86 | air |  |
| 6 | -38.347 | 2.86 | 1.59507 / 35.5 | element 4 |
| 7 | 166.228 | 10.14 | 1.80218 / 44.7 | element 5 |
| 8 | -42.415 | 9.71 | air |  |
| 9 | -24.851 | 4.57 | 1.54739 / 53.6 | element 6 |
| 10 | -35.397 | 58.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the second and the third lens component.
