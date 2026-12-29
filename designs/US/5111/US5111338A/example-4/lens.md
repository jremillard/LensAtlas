# Zoom lens, 13 elements, 28.8 to 194 mm, f/4.1 to 9.2

- lens: US5111338A/example-4
- source: US5111338A
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 4.1 to 9.2
- half_field_deg: 36.9 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom Lens". It has 13 elements with spherical
surfaces only. The focal length is 28.8 to 194 mm at f/4.1 to 9.2, with a half field of 36.9 to 6.35
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 36.9 | 57.32 | 0.72 | 10.33 | 7.052645 |
| 2 | 92.57 | not given | not given | 13.75 | 5.24 | 1.25 | 45.326948 |
| 3 | 194 | 9.2 | 6.35 | 1.09 | 1 | 4.29 | 97.001152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1102.99 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 29.12 | 3.98 | air |  |
| 3 | 30.24 | 5.5 | 1.68893 / 31.1 | element 2 |
| 4 | 50.89 | d4 | air |  |
| 5 | 54.35 | 2.96 | 1.497 / 81.6 | element 3 |
| 6 | -267.62 | 0.09 | air |  |
| 7 | 26.69 | 4 | 1.48749 / 70.2 | element 4 |
| 8 | 63.4 | 0.09 | air |  |
| 9 | 18.39 | 4.72 | 1.48749 / 70.2 | element 5 |
| 10 | 48.06 | 3.3 | air |  |
| 11 | infinity | 2.52 | air | stop |
| 12 | -703.3 | 1.26 | 1.834 / 37.2 | element 6 |
| 13 | 16.78 | 1.18 | air |  |
| 14 | 24.12 | 2.83 | 1.48749 / 70.2 | element 7 |
| 15 | -123.77 | d15 | air |  |
| 16 | 49.06 | 2.5 | 1.53172 / 48.9 | element 8 |
| 17 | -61.27 | 0.07 | air |  |
| 18 | -107.95 | 2.03 | 1.7859 / 44.2 | element 9 |
| 19 | 59.74 | 0.32 | air |  |
| 20 | 111.87 | 1.97 | 1.56732 / 42.8 | element 10 |
| 21 | -621.42 | d21 | air |  |
| 22 | 45.3 | 3.86 | 1.68893 / 31.1 | element 11 |
| 23 | -105.41 | 1.31 | air |  |
| 24 | -40.69 | 1.34 | 1.71299 / 53.8 | element 12 |
| 25 | -127.98 | 3.7 | air |  |
| 26 | -21.73 | 1.67 | 1.6968 / 55.5 | element 13 |
| 27 | -135.01 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 92.57 | mm | 0.37 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
