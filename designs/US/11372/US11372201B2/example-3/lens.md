# Telephoto lens, 11 elements, 582 mm, f/11.31

- lens: US11372201B2/example-3
- source: US11372201B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 582
- f_number: 11.31
- half_field_deg: 2.13
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
having the same". It has 11 elements with spherical surfaces only. The focal length is 582 mm at
f/11.31, with a half field of 2.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.305 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.448 | 4.39 | 1.59349 / 67 | element 1 |
| 2 | 245.324 | 9.88 | air |  |
| 3 | 54.814 | 10 | 1.43875 / 94.7 | element 2 |
| 4 | -294.426 | 8.61 | air |  |
| 5 | 59.825 | 5.12 | 1.43875 / 94.7 | element 3 |
| 6 | 631.348 | 1.04 | air |  |
| 7 | -254.244 | 1.3 | 1.741 / 52.6 | element 4 |
| 8 | 50.472 | 73.9 | air |  |
| 9 | 64.215 | 1.81 | 1.497 / 81.5 | element 5 |
| 10 | 103.624 | 2.1 | air |  |
| 11 | infinity | 5 | air | stop |
| 12 | -63.723 | 1 | 1.91082 / 35.3 | element 6 |
| 13 | 87.812 | 3 | 1.738 / 32.3 | element 7 |
| 14 | -56.968 | 11.15 | air |  |
| 15 | 115.364 | 3.17 | 1.738 / 32.3 | element 8 |
| 16 | -37.33 | 2.45 | 1.497 / 81.5 | element 9 |
| 17 | 180.804 | 0.79 | air |  |
| 18 | -66.872 | 1.38 | 1.91082 / 35.3 | element 10 |
| 19 | 79.176 | 2.11 | air |  |
| 20 | -814.769 | 1.89 | 1.48749 / 70.2 | element 11 |
| 21 | -67.269 | 178.41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 582 | mm | 2.33 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 178.41 | mm | 0.714 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
