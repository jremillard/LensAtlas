# Zoom projection lens, 8 elements, 117 mm, f/4.5

- lens: US5644435A/embodiment-1
- source: US5644435A
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 117
- f_number: 4.5
- half_field_deg: 24.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 8 elements with spherical surfaces only. The focal length
is 117 mm at f/4.5, with a half field of 24.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.74 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.48264 | 2 | 1.834 / 37.35 | element 1 |
| 2 | 49.9263 | 15.38 | air |  |
| 3 | -429.10976 | 2 | 1.712999 / 53.94 | element 2 |
| 4 | 112.1686 | 4.6 | air |  |
| 5 | 81.09217 | 8 | 1.728251 / 28.32 | element 3 |
| 6 | 807.26338 | 44.09 | air |  |
| 7 | infinity | 6 | 1.712999 / 53.94 | element 4 |
| 8 | -155.5925 | 0.3 | air |  |
| 9 | 81.20685 | 5 | 1.516798 / 64.2 | element 5 |
| 10 | 302.33825 | 25.88 | air |  |
| 11 | infinity | 5.35 | air | stop |
| 12 | -56.80327 | 5.5 | 1.717359 / 29.5 | element 6 |
| 13 | 238.43487 | 7.6 | air |  |
| 14 | -167.34231 | 5 | 1.712999 / 53.94 | element 7 |
| 15 | -66.76728 | 0.3 | air |  |
| 16 | -1070.56266 | 8 | 1.563839 / 60.83 | element 8 |
| 17 | -67.37806 | 186.450058 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
