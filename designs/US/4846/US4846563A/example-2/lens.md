# Zoom lens, 14 elements, 1 to 5.56 mm

- lens: US4846563A/example-2
- source: US4846563A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.56
- f_number: not given
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens of large aperture ratio".
It has 14 elements with spherical surfaces only. The focal length is 1 to 5.56 mm, with a half field
of 23.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | 23.8 | 0.0907 | 1.5412 | 0.2329 | 1.189995 |
| 2 | 5.56 | not given | not given | 1.5128 | 0.2586 | 0.0934 | 1.190221 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9314 | 0.0945 | 1.80518 / 25.4 | element 1 |
| 2 | 2.3926 | 0.5042 | 1.51633 / 64.1 | element 2 |
| 3 | -10.2219 | 0.0118 | air |  |
| 4 | 2.1255 | 0.3624 | 1.60311 / 60.7 | element 3 |
| 5 | 11.9694 | d5 | air |  |
| 6 | 5.5784 | 0.063 | 1.6968 / 55.5 | element 4 |
| 7 | 0.9197 | 0.2721 | air |  |
| 8 | -1.185 | 0.063 | 1.6968 / 55.5 | element 5 |
| 9 | 1.1855 | 0.2285 | 1.84666 / 23.9 | element 6 |
| 10 | 10.6989 | d10 | air |  |
| 11 | -2.1763 | 0.0788 | 1.713 / 53.8 | element 7 |
| 12 | -40.323 | d12 | air |  |
| 13 | 9.2309 | 0.3545 | 1.6968 / 55.5 | element 8 |
| 14 | -1.7155 | 0.0788 | air |  |
| 15 | infinity | 0.18 | air | stop |
| 16 | 3.0328 | 0.2758 | 1.65844 / 50.9 | element 9 |
| 17 | -7.4073 | 0.1534 | air |  |
| 18 | -1.7877 | 0.0867 | 1.84666 / 23.9 | element 10 |
| 19 | -6.5984 | 0.0118 | air |  |
| 20 | 1.5956 | 0.2994 | 1.56384 / 60.7 | element 11 |
| 21 | 7.4734 | 0.8036 | air |  |
| 22 | 4.0283 | 0.063 | 1.834 / 37.2 | element 12 |
| 23 | 1.1962 | 0.0561 | air |  |
| 24 | 1.6708 | 0.323 | 1.51823 / 59 | element 13 |
| 25 | -2.3852 | 0.0118 | air |  |
| 26 | 2.9824 | 0.1418 | 1.51742 / 52.4 | element 14 |
| 27 | infinity | 0.3151 | air |  |
| 28 | infinity | 0.3151 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 5.56 | mm | 0.0222 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
