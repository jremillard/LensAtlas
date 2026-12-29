# Camera lens, 9 elements, 85 mm, f/1.43

- lens: US5627686A/embodiment-2
- source: US5627686A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large-aperture medium-range telephoto lens
system". It has 9 elements with spherical surfaces only. The focal length is 85 mm at f/1.43, with a
half field of 14.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.8 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4021 | 12.4 | 1.6935 / 53.76 | element 1 |
| 2 | -900.4057 | 3 | 1.75692 / 31.62 | element 2 |
| 3 | 363.1686 | 0.7516 | air |  |
| 4 | 42.5483 | 5.2 | 1.80411 / 46.53 | element 3 |
| 5 | 70.2957 | 4.5 | air |  |
| 6 | 106.0933 | 2.4 | 1.71736 / 29.46 | element 4 |
| 7 | 31.1235 | 16.998 | air |  |
| 8 | 41.8779 | 4 | 1.80454 / 39.61 | element 5 |
| 9 | 107.7349 | 2.8 | air |  |
| 10 | -78.9278 | 2.2 | 1.64831 / 33.75 | element 6 |
| 11 | 40.555 | 7.6 | air |  |
| 12 | -89.3558 | 2 | 1.6727 / 32.17 | element 7 |
| 13 | 46.452 | 10.9 | 1.86994 / 39.81 | element 8 |
| 14 | -58.3778 | 0.2 | air |  |
| 15 | 73.6735 | 4.7 | 1.78797 / 47.47 | element 9 |
| 16 | 542.5546 | 38.19859 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.2 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
- Stop: the text puts it behind the biconcave lens of the third lens unit.
