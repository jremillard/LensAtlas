# Zoom projection lens, 9 elements, 117 mm, f/4.5

- lens: US5644435A/embodiment-6
- source: US5644435A
- example: Embodiment 6, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 117
- f_number: 4.5
- half_field_deg: 24.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 9 elements with spherical surfaces only. The focal length
is 117 mm at f/4.5, with a half field of 24.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.11185 | 3.8 | 1.834 / 37.3 | element 1 |
| 2 | 46.7579 | 6.72 | air |  |
| 3 | 76.26586 | 3.8 | 1.834 / 37.3 | element 2 |
| 4 | 66.02314 | 12.15 | air |  |
| 5 | -161.72941 | 3.8 | 1.713 / 53.9 | element 3 |
| 6 | 164.16688 | 0.3 | air |  |
| 7 | 82.55982 | 8 | 1.726179 / 28.52 | element 4 |
| 8 | -1955.58972 | 43.7 | air |  |
| 9 | 177.77296 | 6 | 1.713 / 53.9 | element 5 |
| 10 | -440.77802 | 0.3 | air |  |
| 11 | 79.09526 | 5 | 1.554694 / 58.03 | element 6 |
| 12 | 230.48676 | 21.56 | air |  |
| 13 | infinity | 4.87 | air | stop |
| 14 | -68.37233 | 3.8 | 1.820979 / 30.99 | element 7 |
| 15 | 131.34733 | 5.85 | air |  |
| 16 | -139.94204 | 7.06 | 1.713 / 53.9 | element 8 |
| 17 | -76.61984 | 0.3 | air |  |
| 18 | 282.31775 | 8 | 1.612013 / 60.72 | element 9 |
| 19 | -65.60355 | 187.249715 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
