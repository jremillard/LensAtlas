# Camera lens, 6 elements, 100 mm, f/2

- lens: US4444473A/embodiment-2
- source: US4444473A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Gauss type lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 9.56 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.94 | 8.5 | 1.7545 / 51.6 | element 1 |
| 2 | 295.62 | 0.3 | air |  |
| 3 | 37.26 | 6.25 | 1.6783 / 49 | element 2 |
| 4 | 51.2 | 2.45 | air |  |
| 5 | 125 | 2.26 | 1.6727 / 32.2 | element 3 |
| 6 | 27.32 | 19.12 | air |  |
| 7 | -31.5 | 2.07 | 1.6166 / 36.7 | element 4 |
| 8 | 113.83 | 9.65 | 1.6583 / 58.5 | element 5 |
| 9 | -45.12 | 0.3 | air |  |
| 10 | 859.66 | 5.5 | 1.7015 / 41.2 | element 6 |
| 11 | -67.04 | 71.973123 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.01 | mm | 0.288 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: as in every Gauss type lens it is between the two hollow surfaces. The middle of the space
  is taken.
