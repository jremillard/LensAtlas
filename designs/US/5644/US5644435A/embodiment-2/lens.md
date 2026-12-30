# Zoom projection lens, 8 elements, 117 mm, f/4.5

- lens: US5644435A/embodiment-2
- source: US5644435A
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 117
- f_number: 4.5
- half_field_deg: 24.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Zoom lens system and
projection-type display apparatus". It has 8 elements with spherical surfaces only. The focal length
is 117 mm at f/4.5, with a half field of 24.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.44523 | 3.8 | 1.834 / 37.35 | element 1 |
| 2 | 48.76589 | 15.5 | air |  |
| 3 | -386.84997 | 3.8 | 1.712999 / 53.94 | element 2 |
| 4 | 111.07785 | 3.59 | air |  |
| 5 | 79.1798 | 8 | 1.728251 / 28.32 | element 3 |
| 6 | 914.40918 | 43.04 | air |  |
| 7 | infinity | 6 | 1.712999 / 53.94 | element 4 |
| 8 | -150.26591 | 0.3 | air |  |
| 9 | 82.5005 | 5 | 1.516798 / 64.2 | element 5 |
| 10 | 320.65297 | 24.27 | air |  |
| 11 | infinity | 5.49 | air | stop |
| 12 | -55.15337 | 5.5 | 1.717359 / 29.5 | element 6 |
| 13 | 259.9815 | 7.41 | air |  |
| 14 | -146.49466 | 5 | 1.712999 / 53.94 | element 7 |
| 15 | -63.88569 | 0.3 | air |  |
| 16 | -977.80369 | 8 | 1.563839 / 60.83 | element 8 |
| 17 | -65.8604 | 186.457803 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
