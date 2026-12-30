# Zoom projection lens, 9 elements, 117 mm, f/4.5

- lens: US5644435A/embodiment-5
- source: US5644435A
- example: Embodiment 5, in text.md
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
| 1 | 83.97432 | 3.8 | 1.806 / 40.7 | element 1 |
| 2 | 46.70251 | 6.68 | air |  |
| 3 | 75.47414 | 3.8 | 1.806 / 40.7 | element 2 |
| 4 | 64.1665 | 12.31 | air |  |
| 5 | -167.19973 | 3.8 | 1.713 / 53.9 | element 3 |
| 6 | 165.96583 | 0.3 | air |  |
| 7 | 81.10987 | 8 | 1.701215 / 29.44 | element 4 |
| 8 | -2448.18779 | 43.62 | air |  |
| 9 | 171.65234 | 6 | 1.713 / 53.9 | element 5 |
| 10 | -474.39115 | 0.3 | air |  |
| 11 | 79.41413 | 5 | 1.542414 / 64.82 | element 6 |
| 12 | 235.59711 | 21.32 | air |  |
| 13 | infinity | 4.92 | air | stop |
| 14 | -67.96841 | 3.8 | 1.795407 / 31.61 | element 7 |
| 15 | 128.02032 | 5.96 | air |  |
| 16 | -140.50475 | 7.1 | 1.713 / 53.9 | element 8 |
| 17 | -76.51524 | 0.3 | air |  |
| 18 | 268.32473 | 8 | 1.595464 / 61.63 | element 9 |
| 19 | -65.75338 | 187.261961 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117 | mm | 0.468 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
