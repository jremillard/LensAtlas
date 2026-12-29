# Zoom lens, 13 elements, 217.1 to 310.45 mm, f/4.5

- lens: US5257134A/example-2
- source: US5257134A
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 217.1 to 310.45
- f_number: 4.5
- half_field_deg: 20.8 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 217.1 to 310.45 mm at f/4.5, with a half field of 20.8 to 14.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d28 |
|---|---|---|---|---|---|---|
| 1 | 217.1 | 4.5 | 20.8 | 5.47 | 41.32 | 341.098545 |
| 2 | 260.51 | 4.5 | not given | 19.99 | 24.57 | 343.400049 |
| 3 | 310.45 | 4.5 | 14.9 | 29.36 | 4.53 | 354.160233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300.45 | 6.39 | 1.80518 / 25.4 | element 1 |
| 2 | 152.05 | 13 | 1.51633 / 64.1 | element 2 |
| 3 | -791.66 | 0.2 | air |  |
| 4 | 129.95 | 10.7 | 1.51633 / 64.1 | element 3 |
| 5 | 7202.78 | d5 | air |  |
| 6 | -497.21 | 3.79 | 1.60311 / 60.7 | element 4 |
| 7 | 54.88 | 10.49 | air |  |
| 8 | -165.74 | 2.93 | 1.71299 / 53.8 | element 5 |
| 9 | 195.16 | 1.53 | air |  |
| 10 | 97.14 | 10 | 1.74077 / 27.8 | element 6 |
| 11 | -1683.87 | 20.73 | air |  |
| 12 | -79.21 | 19.64 | 1.51633 / 64.1 | element 7 |
| 13 | -93.03 | d13 | air |  |
| 14 | infinity | 1.91 | air | stop |
| 15 | -709.45 | 6.73 | 1.48749 / 70.2 | element 8 |
| 16 | -140.48 | 0.2 | air |  |
| 17 | 127.5 | 9.33 | 1.48749 / 70.2 | element 9 |
| 18 | 2692.93 | 13.5 | air |  |
| 19 | -133 | 6.22 | 1.834 / 37.2 | element 10 |
| 20 | -292.1 | 40 | air |  |
| 21 | -386.93 | 3.97 | 1.834 / 37.2 | element 11 |
| 22 | 320.77 | 5.42 | air |  |
| 23 | -1312.65 | 8.04 | 1.497 / 81.6 | element 12 |
| 24 | -139.64 | 0.2 | air |  |
| 25 | 684.45 | 12.01 | 1.48749 / 70.2 | element 13 |
| 26 | -133.31 | 5 | air |  |
| 27 | infinity | 15 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 217.1 | mm | 0.868 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 260.51 | mm | 1.04 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 310.45 | mm | 1.24 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
