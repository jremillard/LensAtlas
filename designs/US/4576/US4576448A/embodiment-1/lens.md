# Camera lens, 5 elements, 100 mm, f/3.5

- lens: US4576448A/embodiment-1
- source: US4576448A
- example: Embodiment 1, in text.md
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
- Stop: 3.4726 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.9278 | 10.6219 | 1.883 / 40.76 | element 1 |
| 2 | 71.8243 | 4.9584 | air |  |
| 3 | -251.7459 | 3.4445 | 1.80518 / 25.43 | element 2 |
| 4 | 35.6209 | 2.5517 | air |  |
| 5 | 42.5414 | 9.3616 | 1.72 / 41.98 | element 3 |
| 6 | -1096.6423 | 6.9452 | air |  |
| 7 | 95.5924 | 22.8878 | 1.5927 / 35.29 | element 4 |
| 8 | -51.5733 | 6.3414 | air |  |
| 9 | -29.3375 | 3.4448 | 1.62606 / 39.21 | element 5 |
| 10 | -177.0669 | 41.515211 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/3.5 and a full angle of about 70 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is in front of the fourth lens. The middle of the space is taken.
