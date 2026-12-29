# Zoom lens, 11 elements, 106.83 to 203.88 mm, f/4.5

- lens: US5257134A/example-4
- source: US5257134A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 106.83 to 203.88
- f_number: 4.5
- half_field_deg: 19.9 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 106.83 to 203.88 mm at f/4.5, with a half field of 19.9 to 10.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 106.83 | 4.5 | 19.9 | 3.02 | 38.92 | 197.72249 |
| 2 | 148.88 | 4.5 | not given | 13.92 | 23.38 | 202.062974 |
| 3 | 203.88 | 4.5 | 10.3 | 20.04 | 4.31 | 214.875085 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.16 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 77.73 | 8.4 | 1.51633 / 64.1 | element 2 |
| 3 | -196.87 | 0.2 | air |  |
| 4 | 59.58 | 6 | 1.51633 / 64.1 | element 3 |
| 5 | 325.07 | d5 | air |  |
| 6 | 238.1 | 1.8 | 1.6968 / 55.5 | element 4 |
| 7 | 34.72 | 7.39 | air |  |
| 8 | -49.15 | 1.7 | 1.71299 / 53.8 | element 5 |
| 9 | 84.48 | 2.11 | air |  |
| 10 | 81.21 | 5.25 | 1.84666 / 23.9 | element 6 |
| 11 | -226.79 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 655.8 | 7 | 1.51742 / 52.4 | element 7 |
| 14 | -50.87 | 1.35 | air |  |
| 15 | -40.13 | 2.1 | 1.7725 / 49.6 | element 8 |
| 16 | -62.86 | 31.11 | air |  |
| 17 | -192.16 | 3 | 1.80518 / 25.4 | element 9 |
| 18 | 192.16 | 11.85 | 1.51633 / 64.1 | element 10 |
| 19 | -59.83 | 0.2 | air |  |
| 20 | 1636.82 | 6.3 | 1.51633 / 64.1 | element 11 |
| 21 | -126.64 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 106.83 | mm | 0.427 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 148.88 | mm | 0.596 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 203.88 | mm | 0.816 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
