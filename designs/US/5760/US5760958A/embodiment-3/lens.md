# Zoom lens, 7 elements, 38.999 to 87.38 mm, f/3.82 to 8.55

- lens: US5760958A/embodiment-3
- source: US5760958A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.999 to 87.38
- f_number: 3.82 to 8.55
- half_field_deg: 28.11 to 13.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens with antivibration function". It
has 7 elements with spherical surfaces only. The focal length is 38.999 to 87.38 mm at f/3.82 to
8.55, with a half field of 28.11 to 13.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 38.9993 | 3.82 | 28.115 | 13.1796 | 7.224857 |
| 2 | 54.9988 | not given | not given | 7.5746 | 21.615694 |
| 3 | 87.3802 | 8.55 | 13.87 | 2.5116 | 50.73726 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.147 | 2.2 | 1.51454 / 54.6 | element 1 |
| 2 | 46.703 | 2 | air |  |
| 3 | -18.818 | 2.3 | 1.77279 / 49.4 | element 2 |
| 4 | 16.517 | 7 | 1.5186 / 69.9 | element 3 |
| 5 | -16.409 | 0.3 | air |  |
| 6 | 30.082 | 3.7 | 1.49782 / 82.6 | element 4 |
| 7 | -35.224 | 1.2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -101.873 | 3.8 | 1.7495 / 35.2 | element 5 |
| 10 | -20.49 | 1.3 | air |  |
| 11 | -22.677 | 1.1 | 1.86994 / 39.8 | element 6 |
| 12 | 4993.416 | 6 | air |  |
| 13 | -13.767 | 1.3 | 1.59319 / 67.9 | element 7 |
| 14 | -46.307 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9993 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 54.9988 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 87.3802 | mm | 0.35 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
