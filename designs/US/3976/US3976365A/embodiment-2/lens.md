# Camera lens, 10 elements, 1 mm, f/2

- lens: US3976365A/embodiment-2
- source: US3976365A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large-aperture, ultra wide angle
photographic lens system". It has 10 elements with spherical surfaces only. The focal length is 1 mm
at f/2, with a half field of 46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.03955 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2985 | 0.1861 | 1.72 / 43.7 | element 1 |
| 2 | 6.1755 | 0.006 | air |  |
| 3 | 1.2449 | 0.0698 | 1.72 / 50.4 | element 2 |
| 4 | 0.5505 | 0.2117 | air |  |
| 5 | 2.718 | 0.0698 | 1.757 / 47.9 | element 3 |
| 6 | 0.6417 | 0.0921 | air |  |
| 7 | 3.1449 | 0.5624 | 1.61659 / 36.6 | element 4 |
| 8 | -6.8093 | 0.0047 | air |  |
| 9 | 1.1094 | 0.0698 | 1.67 / 57.3 | element 5 |
| 10 | 0.6664 | 0.3582 | 1.5927 / 35.5 | element 6 |
| 11 | -2.2077 | 0.0791 | air |  |
| 12 | -19.9488 | 0.2256 | 1.762 / 40.2 | element 7 |
| 13 | -0.8204 | 0.0698 | 1.80518 / 25.4 | element 8 |
| 14 | 1.5855 | 0.1037 | air |  |
| 15 | -4.4064 | 0.1303 | 1.618 / 63.4 | element 9 |
| 16 | -0.9207 | 0.007 | air |  |
| 17 | 7.4043 | 0.1396 | 1.6968 / 55.6 | element 10 |
| 18 | -1.8352 | 1.744904 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.7442 | mm | 0.00698 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full angle of about 92 degrees for the lenses of this invention, not for
  this table alone.
- Stop: the text says that it is behind the thick cemented component. The middle of the space is
  taken.
