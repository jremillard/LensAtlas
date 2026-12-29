# Camera lens, 5 elements, 100 mm, f/3.5

- lens: US4576448A/embodiment-12
- source: US4576448A
- example: Embodiment 12, in text.md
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
- Stop: 3.921 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.5897 | 11.6678 | 1.883 / 40.76 | element 1 |
| 2 | 68.2036 | 4.6671 | air |  |
| 3 | -469.2025 | 2.9029 | 1.84666 / 23.88 | element 2 |
| 4 | 30.4475 | 2.5546 | air |  |
| 5 | 36.6517 | 9.9167 | 1.72047 / 34.72 | element 3 |
| 6 | 1481.273 | 7.842 | air |  |
| 7 | 86.3452 | 19.2011 | 1.66446 / 35.71 | element 4 |
| 8 | -45.2419 | 5.0184 | air |  |
| 9 | -29.6013 | 6.1629 | 1.834 / 37.16 | element 5 |
| 10 | -167.4479 | 40.352821 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/3.5 and a full angle of about 70 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is in front of the fourth lens. The middle of the space is taken.
