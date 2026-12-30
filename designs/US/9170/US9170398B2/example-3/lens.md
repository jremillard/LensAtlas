# Camera lens, 7 elements, 16 mm, f/1.43

- lens: US9170398B2/example-3
- source: US9170398B2
- example: Example 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 1.43
- half_field_deg: 18.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system and imaging system
including the same". It has 7 elements with spherical surfaces only. The focal length is 16 mm at
f/1.43, with a half field of 18.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.675 | 2.47 | 1.7725 / 49.6 | element 1 |
| 2 | 235.573 | 0.3 | air |  |
| 3 | 10.694 | 2.49 | 1.51742 / 52.43 | element 2 |
| 4 | 6.35 | 5.12 | air |  |
| 5 | infinity | 2.77 | air | stop |
| 6 | -6.946 | 3.2 | 1.80518 / 25.42 | element 3 |
| 7 | 509.112 | 3.25 | 1.7725 / 49.6 | element 4 |
| 8 | -10.808 | 0.3 | air |  |
| 9 | 80.386 | 2.7 | 1.834 / 37.16 | element 5 |
| 10 | -23.263 | 0.3 | air |  |
| 11 | 20.921 | 3 | 1.84666 / 23.78 | element 6 |
| 12 | 11.085 | 0.99 | air |  |
| 13 | 12.51 | 3.45 | 1.713 / 53.87 | element 7 |
| 14 | 224.93 | 9.75 | air |  |
| 15 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.500377 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
