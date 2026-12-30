# Telephoto lens, 14 elements, 180 mm, f/3.6

- lens: US6825994B2/example-2
- source: US6825994B2
- example: Example 2, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- f_number: 3.6
- half_field_deg: 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Photographic optical system". It has 14
elements with spherical surfaces only. The focal length is 180 mm at f/3.6, with a half field of 8.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 279.775 | 4.26 | 1.48749 / 70.2 | element 1 |
| 2 | -186.595 | 0.2 | air |  |
| 3 | 110.269 | 7.28 | 1.497 / 81.5 | element 2 |
| 4 | -97.507 | 2.15 | air |  |
| 5 | -86.393 | 2.7 | 1.801 / 35 | element 3 |
| 6 | -635.935 | 0.2 | air |  |
| 7 | 76.257 | 4.16 | 1.497 / 81.5 | element 4 |
| 8 | 231.844 | 4.16 | air |  |
| 9 | 51.076 | 2.9 | 1.80518 / 25.4 | element 5 |
| 10 | 39.965 | 1.32 | air |  |
| 11 | 52.06 | 6.1 | 1.48749 / 70.2 | element 6 |
| 12 | -185.722 | 3.18 | air |  |
| 13 | -237.871 | 1.8 | 1.883 / 40.8 | element 7 |
| 14 | 37.154 | 5.41 | air |  |
| 15 | -74.883 | 1.6 | 1.48749 / 70.2 | element 8 |
| 16 | 39.723 | 5.08 | 1.84666 / 23.9 | element 9 |
| 17 | 1102.912 | 19.23 | air |  |
| 18 | infinity | 16.89 | air | stop |
| 19 | 35.225 | 6.5 | 1.762 / 40.1 | element 10 |
| 20 | infinity | 0.15 | air |  |
| 21 | 91.321 | 6.5 | 1.497 / 81.5 | element 11 |
| 22 | -46.982 | 2 | 1.5927 / 35.3 | element 12 |
| 23 | 23.402 | 33.24 | air |  |
| 24 | infinity | 11.36 | air |  |
| 25 | -29.524 | 3 | 1.834 / 37.2 | element 13 |
| 26 | -40.413 | 0.15 | air |  |
| 27 | 132.537 | 6.28 | 1.48749 / 70.2 | element 14 |
| 28 | -55.659 | 67.734328 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 12, 17, 18, 23 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
