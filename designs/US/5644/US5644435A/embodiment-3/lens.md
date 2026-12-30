# Zoom projection lens, 8 elements, 117 mm, f/4.5

- lens: US5644435A/embodiment-3
- source: US5644435A
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 117
- f_number: 4.5
- half_field_deg: 24.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 8 elements with spherical surfaces only. The focal length
is 117 mm at f/4.5, with a half field of 24.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.58 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.11306 | 3.8 | 1.834 / 37.35 | element 1 |
| 2 | 47.39013 | 19.01 | air |  |
| 3 | -169.12732 | 3.8 | 1.712999 / 53.94 | element 2 |
| 4 | 144.41371 | 0.3 | air |  |
| 5 | 84.27286 | 8 | 1.728251 / 28.32 | element 3 |
| 6 | -872.36087 | 47.01 | air |  |
| 7 | 182.6112 | 6 | 1.712999 / 53.94 | element 4 |
| 8 | -390.99953 | 0.3 | air |  |
| 9 | 82.28925 | 5 | 1.516798 / 64.2 | element 5 |
| 10 | 248.85672 | 20.64 | air |  |
| 11 | infinity | 5.01 | air | stop |
| 12 | -67.62239 | 3.8 | 1.717359 / 29.5 | element 6 |
| 13 | 133.51426 | 6.93 | air |  |
| 14 | -138.40205 | 7.1 | 1.712999 / 53.94 | element 7 |
| 15 | -76.74436 | 0.3 | air |  |
| 16 | 388.3588 | 8 | 1.563839 / 60.83 | element 8 |
| 17 | -67.77176 | 187.243897 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
