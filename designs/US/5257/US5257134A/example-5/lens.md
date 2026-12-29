# Zoom lens, 11 elements, 106.77 to 202.86 mm, f/4.5

- lens: US5257134A/example-5
- source: US5257134A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 106.77 to 202.86
- f_number: 4.5
- half_field_deg: 19.9 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 106.77 to 202.86 mm at f/4.5, with a half field of 19.9 to 10.3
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d22 |
|---|---|---|---|---|---|---|
| 1 | 106.77 | 4.5 | 19.9 | 1.63 | 38.23 | 197.160283 |
| 2 | 149.47 | 4.5 | not given | 13.45 | 23.66 | 199.91236 |
| 3 | 202.86 | 4.5 | 10.3 | 19.75 | 5.98 | 211.289193 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.62 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 69.38 | 7.33 | 1.51633 / 64.1 | element 2 |
| 3 | -273.25 | 0.2 | air |  |
| 4 | 65.2 | 5.45 | 1.51633 / 64.1 | element 3 |
| 5 | 743.16 | d5 | air |  |
| 6 | 575.41 | 1.8 | 1.6968 / 55.5 | element 4 |
| 7 | 32.91 | 7.4 | air |  |
| 8 | -47.06 | 1.6 | 1.71299 / 53.8 | element 5 |
| 9 | 106.61 | 1.36 | air |  |
| 10 | 80.75 | 5 | 1.80518 / 25.4 | element 6 |
| 11 | -147.08 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 192.49 | 5.37 | 1.51633 / 64.1 | element 7 |
| 14 | -81 | 2.8 | air |  |
| 15 | -39.83 | 4.51 | 1.7859 / 44.2 | element 8 |
| 16 | -49.69 | 33.49 | air |  |
| 17 | -258.28 | 2.7 | 1.84666 / 23.9 | element 9 |
| 18 | 245.63 | 1.15 | air |  |
| 19 | 569.29 | 9.5 | 1.51633 / 64.1 | element 10 |
| 20 | -62.54 | 0.2 | air |  |
| 21 | 969.95 | 5.3 | 1.51633 / 64.1 | element 11 |
| 22 | -153.12 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 106.77 | mm | 0.427 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 149.47 | mm | 0.598 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 202.86 | mm | 0.811 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
