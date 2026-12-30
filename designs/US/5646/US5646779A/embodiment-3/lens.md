# Camera lens, 11 elements, 300.2 mm, f/4.1

- lens: US5646779A/embodiment-3
- source: US5646779A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300.2
- f_number: 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system capable of correcting image
position". It has 11 elements with spherical surfaces only. The focal length is 300.2 mm at f/4.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 21 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.0816 | 8.2 | 1.4645 / 65.77 | element 1 |
| 2 | 12925.7 | 0.1 | air |  |
| 3 | 88.4396 | 10.7 | 1.49782 / 82.52 | element 2 |
| 4 | -375.6027 | 3.5 | air |  |
| 5 | -314.3022 | 4.3 | 1.75692 / 31.62 | element 3 |
| 6 | 376.0759 | 29.5 | air |  |
| 7 | 117.6603 | 2 | 1.64 / 60.03 | element 4 |
| 8 | 33.3901 | 10 | 1.49782 / 82.52 | element 5 |
| 9 | 349.1704 | 9.46857 | air |  |
| 10 | 241.3745 | 6 | 1.75692 / 31.62 | element 6 |
| 11 | -59.9463 | 1.8 | 1.59319 / 67.87 | element 7 |
| 12 | 101.3219 | 4.1 | air |  |
| 13 | -146.0549 | 1.8 | 1.84042 / 43.35 | element 8 |
| 14 | 62.0532 | 12.09228 | air |  |
| 15 | 223.5495 | 5 | 1.5186 / 69.98 | element 9 |
| 16 | -60.3073 | 1.6 | air |  |
| 17 | -43.2315 | 5.5 | 1.80458 / 25.5 | element 10 |
| 18 | -325.5062 | 4.4 | air |  |
| 19 | -2967.4938 | 4.5 | 1.74 / 28.19 | element 11 |
| 20 | -56.5331 | 10 | air |  |
| 21 | infinity | 23.7 | air | stop |
| 22 | infinity | 2 | 1.5168 / 64.1 |  |
| 23 | infinity | 88.769 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300.2 | mm | 1.2 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 9, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
