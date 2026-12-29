# Camera lens, 5 elements, 100 mm, f/3.5

- lens: US4576448A/embodiment-5
- source: US4576448A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system for compact
cameras". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with
a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.93905 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.0501 | 11.6679 | 1.883 / 40.76 | element 1 |
| 2 | 70.2468 | 4.6672 | air |  |
| 3 | -215.0498 | 3.4483 | 1.80518 / 25.43 | element 2 |
| 4 | 41.129 | 2.5545 | air |  |
| 5 | 44.6558 | 9.3717 | 1.72 / 43.7 | element 3 |
| 6 | -1355.6606 | 5.8781 | air |  |
| 7 | 92.5723 | 22.5159 | 1.5927 / 35.29 | element 4 |
| 8 | -50.0412 | 5.4097 | air |  |
| 9 | -28.125 | 6.9005 | 1.62606 / 39.21 | element 5 |
| 10 | -172.7446 | 40.82776 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/3.5 and a full angle of about 70 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is in front of the fourth lens. The middle of the space is taken.
