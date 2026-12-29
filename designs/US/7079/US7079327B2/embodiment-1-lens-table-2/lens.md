# Zoom lens, 15 elements, 12.8 to 761.35 mm

- lens: US7079327B2/embodiment-1-lens-table-2
- source: US7079327B2
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.8 to 761.35
- f_number: not given
- half_field_deg: 8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Large zoom ratio zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 12.8 to 761.35 mm, with a half field of 8 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 |
|---|---|---|---|---|---|---|
| 1 | 12.8 | not given | 8 | 7.56 | 213.47 | 5.55 |
| 2 | 127.96 | not given | not given | 123.02 | 74.65 | 28.91 |
| 3 | 761.35 | not given | not given | 151.13 | 4.96 | 70.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 265.969 | 2.5 | 1.59551 / 39.2 | element 1 |
| 2 | 105.61 | 15.18 | 1.497 / 81.5 | element 2 |
| 3 | -1129.443 | 0.1 | air |  |
| 4 | 119.915 | 11.54 | 1.43875 / 94.9 | element 3 |
| 5 | 726.523 | d5 | air |  |
| 6 | -134.638 | 1.5 | 1.74949 / 35.3 | element 4 |
| 7 | 67.03 | 2.77 | air |  |
| 8 | -55.539 | 5.02 | 1.84665 / 23.8 | element 5 |
| 9 | -20.155 | 1.5 | 1.755 / 52.3 | element 6 |
| 10 | 104.632 | d10 | air |  |
| 11 | 104.584 | 5.9 | 1.755 / 52.3 | element 7 |
| 12 | -119.291 | 0.1 | air |  |
| 13 | 40.853 | 5.24 | 1.84665 / 23.8 | element 8 |
| 14 | 24.97 | 9.36 | 1.497 / 81.5 | element 9 |
| 15 | 203.202 | d15 | air |  |
| 16 | infinity | 6.91 | air | stop |
| 17 | -30.426 | 1.2 | 1.59551 / 39.2 | element 10 |
| 18 | 29.397 | 3.43 | 1.834 / 37.1 | element 11 |
| 19 | -90.158 | 7.39 | air |  |
| 20 | 120.892 | 1.8 | 1.69679 / 55.5 | element 12 |
| 21 | 22.052 | 8 | air |  |
| 22 | 45.268 | 3.81 | 1.497 / 81.5 | element 13 |
| 23 | -24.182 | 0.1 | air |  |
| 24 | -742.863 | 1.2 | 1.804 / 46.6 | element 14 |
| 25 | 14.352 | 4.04 | 1.58144 / 40.7 | element 15 |
| 26 | -88.498 | 0 | air |  |
| 27 | infinity | 4 | 1.51633 / 64 |  |
| 28 | infinity | 32.27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.8 | mm | 0.0512 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 127.96 | mm | 0.512 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 761.35 | mm | 3.05 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
