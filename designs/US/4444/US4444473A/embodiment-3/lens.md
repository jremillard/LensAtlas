# Camera lens, 6 elements, 100 mm, f/2

- lens: US4444473A/embodiment-3
- source: US4444473A
- example: Embodiment 3, in text.md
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
- Stop: 9.265 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.74 | 7.21 | 1.729 / 53.5 | element 1 |
| 2 | 267.03 | 0.3 | air |  |
| 3 | 37.61 | 6.3 | 1.6584 / 50.9 | element 2 |
| 4 | 52.35 | 2.52 | air |  |
| 5 | 127 | 2.32 | 1.6727 / 32.2 | element 3 |
| 6 | 26.89 | 18.53 | air |  |
| 7 | -30.03 | 2.12 | 1.6259 / 35.7 | element 4 |
| 8 | 1035.05 | 8.3 | 1.6779 / 53.4 | element 5 |
| 9 | -45.87 | 0.31 | air |  |
| 10 | 8941.34 | 5 | 1.744 / 44.9 | element 6 |
| 11 | -60.75 | 72.229468 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.21 | mm | 0.289 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: as in every Gauss type lens it is between the two hollow surfaces. The middle of the space
  is taken.
