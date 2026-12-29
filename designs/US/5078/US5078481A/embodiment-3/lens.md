# Zoom lens, 11 elements, 36.23 to 145.03 mm, f/3.6 to 9

- lens: US5078481A/embodiment-3
- source: US5078481A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.23 to 145.03
- f_number: 3.6 to 9
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Magnification changing lens". It has 11
elements with spherical surfaces only. The focal length is 36.23 to 145.03 mm at f/3.6 to 9, with a
half field of 30.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.23 | 3.6 | 30.85 | 24.48 | 8.65 | 0.7 | 9.842683 |
| 2 | 80.14 | not given | not given | 10.9 | 1.76 | 37.46 | 7.719509 |
| 3 | 145.03 | 9 | not given | 1.75 | 0.41 | 80.05 | 4.783174 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.43 | 1.75 | 1.83481 / 42.7 | element 1 |
| 2 | 27.78 | 2.71 | air |  |
| 3 | 31.63 | 4.44 | 1.74077 / 27.8 | element 2 |
| 4 | 563.42 | d4 | air |  |
| 5 | 40.87 | 3.56 | 1.51633 / 64.1 | element 3 |
| 6 | -70.62 | 0.2 | air |  |
| 7 | 28.08 | 5.86 | 1.58267 / 46.4 | element 4 |
| 8 | -28.91 | 1.63 | 1.84666 / 23.9 | element 5 |
| 9 | 161.82 | 5.48 | air |  |
| 10 | infinity | 2.61 | air | stop |
| 11 | 44.12 | 1.33 | 1.834 / 37.2 | element 6 |
| 12 | 22.6 | 0.81 | air |  |
| 13 | 44.1 | 2.48 | 1.68893 / 31.1 | element 7 |
| 14 | -65.35 | d14 | air |  |
| 15 | 512.26 | 2.28 | 1.58144 / 40.8 | element 8 |
| 16 | -35.38 | 0.1 | air |  |
| 17 | 53.4 | 1.3 | 1.834 / 37.2 | element 9 |
| 18 | 29.51 | 5.56 | air |  |
| 19 | -14.7 | 1.5 | 1.60311 / 60.7 | element 10 |
| 20 | -409.71 | d20 | air |  |
| 21 | -499.37 | 3.75 | 1.60311 / 60.7 | element 11 |
| 22 | -72.47 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.23 | mm | 0.145 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 80.14 | mm | 0.321 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 145.03 | mm | 0.58 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
