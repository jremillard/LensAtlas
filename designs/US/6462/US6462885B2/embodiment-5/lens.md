# Zoom lens, 16 elements, 29 to 101.5 mm, f/3.86 to 5.75

- lens: US6462885B2/embodiment-5
- source: US6462885B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.5
- f_number: 3.86 to 5.75
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 16 elements and one aspheric surface. The focal length is 29 to 101.5 mm at f/3.86
to 5.75, with a half field of 36.75 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.86 | 36.75 | 1.8 | 23.15 | 10.14 | 39.00865 |
| 2 | 54 | not given | not given | 17.95 | 10.02 | 8.31 | 55.844091 |
| 3 | 101.5 | 5.75 | 12.05 | 36.6 | 1.35 | 8.09 | 74.309698 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.84 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 98.856 | 6 | 1.658296 / 57.3 | element 2 |
| 3 | -305.171 | 0.15 | air |  |
| 4 | 51.919 | 3 | 1.603112 / 60.7 | element 3 |
| 5 | 80.974 | d5 | air |  |
| 6 | 33.135 | 1.2 | 1.850259 / 32.3 | element 4 |
| 7 | 14.698 | 6.73 | air |  |
| 8 | -66.153 | 1 | 1.712995 / 53.9 | element 5 |
| 9 | 34.324 | 0.2 | air |  |
| 10 | 24.112 | 4.2 | 1.84666 / 23.8 | element 6 |
| 11 | -131.824 | 1.35 | air |  |
| 12 | -32.019 | 1 | 1.743198 / 49.3 | element 7 |
| 13 | -263.558 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 47.41 | 0.9 | 1.800999 / 35 | element 8 |
| 16 | 12.758 | 4.3 | 1.6779 / 55.3 | element 9 |
| 17 | 114.951 | 0.2 | air |  |
| 18 | 26.51 | 3 | 1.6779 / 55.3 | element 10 |
| 19 | -125.081 | 1.3 | air |  |
| 20 | -47.415 | 3 | 1.84666 / 23.8 | element 11 |
| 21 | -18.117 | 0.9 | 1.717362 / 29.5 | element 12 |
| 22 | -311.396 | 1.8 | air |  |
| 23 | 195.852 | 1.8 | 1.67 / 57.3 | element 13 |
| 24 | 7619.687 | d24 | air | asphere |
| 25 | -30.835 | 2.5 | 1.568728 / 63.2 | element 14 |
| 26 | -21.996 | 0.2 | air |  |
| 27 | 72.912 | 4.8 | 1.518206 / 65 | element 15 |
| 28 | -28.835 | 2.18 | air |  |
| 29 | -18.744 | 1.4 | 1.850259 / 32.3 | element 16 |
| 30 | -51.138 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 24 | 1.81112E+04 | 1.77443E-06 | -2.39986E-08 | -5.47733E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent.
