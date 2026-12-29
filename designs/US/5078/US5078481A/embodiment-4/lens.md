# Zoom lens, 11 elements, 36.19 to 66.37 mm, f/2.8 to 6.8

- lens: US5078481A/embodiment-4
- source: US5078481A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.19 to 66.37
- f_number: 2.8 to 6.8
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Magnification changing lens". It has 11
elements with spherical surfaces only. The focal length is 36.19 to 66.37 mm at f/2.8 to 6.8, with a
half field of 30.85 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.19 | 2.8 | 30.85 | 21.9 | 12.74 | 2.33 | 8.976393 |
| 2 | 66.37 | 6.8 | not given | 10.06 | 3.54 | 13.98 | 24.121377 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70.39 | 1.7 | 1.7725 / 49.6 | element 1 |
| 2 | 28.43 | 2.74 | air |  |
| 3 | 34.05 | 4.43 | 1.72825 / 28.5 | element 2 |
| 4 | 840.53 | d4 | air |  |
| 5 | 48.56 | 2.94 | 1.51633 / 64.1 | element 3 |
| 6 | -79.92 | 0.2 | air |  |
| 7 | 31.72 | 4.9 | 1.57135 / 53 | element 4 |
| 8 | -26.41 | 4.02 | 1.84666 / 23.9 | element 5 |
| 9 | 783.46 | 2 | air |  |
| 10 | infinity | 4.2 | air | stop |
| 11 | 64.27 | 0.83 | 1.834 / 37.2 | element 6 |
| 12 | 27.05 | 1.47 | air |  |
| 13 | 57.96 | 3.2 | 1.69895 / 30.1 | element 7 |
| 14 | -40.65 | d14 | air |  |
| 15 | 126.64 | 4.08 | 1.58144 / 40.8 | element 8 |
| 16 | -34.65 | 4.01 | air |  |
| 17 | -25.41 | 1.2 | 1.834 / 37.2 | element 9 |
| 18 | 670.05 | 0.82 | air |  |
| 19 | -146.99 | 1.5 | 1.62299 / 58.1 | element 10 |
| 20 | 72.48 | d20 | air |  |
| 21 | -95.96 | 2 | 1.60311 / 60.7 | element 11 |
| 22 | -243.02 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.19 | mm | 0.145 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 66.37 | mm | 0.265 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
