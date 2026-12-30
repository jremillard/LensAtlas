# Zoom projection lens, 9 elements, 117 mm, f/4.5

- lens: US5644435A/embodiment-4
- source: US5644435A
- example: Embodiment 4, in text.md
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
| 1 | 82.40889 | 3.8 | 1.743999 / 44.87 | element 1 |
| 2 | 47.3828 | 5.77 | air |  |
| 3 | 69.10868 | 3.8 | 1.743999 / 44.87 | element 2 |
| 4 | 55.77233 | 13.35 | air |  |
| 5 | -215.22899 | 3.8 | 1.717 / 47.98 | element 3 |
| 6 | 157.62753 | 0.3 | air |  |
| 7 | 75.68153 | 8 | 1.698944 / 30.05 | element 4 |
| 8 | 689.68823 | 44.39 | air |  |
| 9 | 167.22555 | 6 | 1.650201 / 55.74 | element 5 |
| 10 | -380.66395 | 0.3 | air |  |
| 11 | 80.08665 | 5 | 1.589002 / 48.54 | element 6 |
| 12 | 193.65097 | 20.03 | air |  |
| 13 | infinity | 5.06 | air | stop |
| 14 | -65.18179 | 3.8 | 1.756897 / 31.8 | element 7 |
| 15 | 128.38192 | 5.63 | air |  |
| 16 | -156.34279 | 7.68 | 1.612717 / 58.58 | element 8 |
| 17 | -73.20968 | 0.3 | air |  |
| 18 | 288.32988 | 8 | 1.589128 / 61.25 | element 9 |
| 19 | -65.44143 | 187.30179 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
