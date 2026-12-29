# Zoom lens, 13 elements, 28.8 to 194 mm, f/4.1 to 9.2

- lens: US5111338A/example-5
- source: US5111338A
- example: Example 5, in text.md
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
| 1 | 28.8 | 4.1 | 36.9 | 57.89 | 2.06 | 9.51 | 7.024782 |
| 2 | 95.78 | not given | not given | 11.7 | 5.68 | 1.52 | 44.811758 |
| 3 | 194 | 9.2 | 6.35 | 0.98 | 2.39 | 3.1 | 96.705926 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1588.68 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 29.62 | 4.76 | air |  |
| 3 | 31.37 | 5.49 | 1.68893 / 31.1 | element 2 |
| 4 | 55.84 | d4 | air |  |
| 5 | 41.15 | 3.46 | 1.48749 / 70.2 | element 3 |
| 6 | -422.32 | 0.09 | air |  |
| 7 | 22.09 | 5.07 | 1.51633 / 64.1 | element 4 |
| 8 | 81.17 | 0.09 | air |  |
| 9 | 22.71 | 3.57 | 1.51633 / 64.1 | element 5 |
| 10 | 53.49 | 3.39 | air |  |
| 11 | infinity | 1.94 | air | stop |
| 12 | -171.87 | 1.39 | 2.02244 / 29.1 | element 6 |
| 13 | 17.97 | 0.91 | air |  |
| 14 | 24.83 | 2.98 | 1.56732 / 42.8 | element 7 |
| 15 | -123.12 | d15 | air |  |
| 16 | 153.86 | 2.24 | 1.51742 / 52.4 | element 8 |
| 17 | -42.13 | 0.11 | air |  |
| 18 | -60.28 | 0.78 | 1.7859 / 44.2 | element 9 |
| 19 | 86.88 | 0.44 | air |  |
| 20 | 97.24 | 1.77 | 1.56732 / 42.8 | element 10 |
| 21 | -221.8 | d21 | air |  |
| 22 | 40.51 | 5.66 | 1.68893 / 31.1 | element 11 |
| 23 | -35.72 | 0.99 | air |  |
| 24 | -26.42 | 1.34 | 1.71299 / 53.8 | element 12 |
| 25 | -193.52 | 3.77 | air |  |
| 26 | -23.84 | 1.67 | 1.6968 / 55.5 | element 13 |
| 27 | -400.66 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 95.78 | mm | 0.383 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
