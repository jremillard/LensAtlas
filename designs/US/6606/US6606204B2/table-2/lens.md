# Zoom lens, 14 elements, 51.64 to 108.43 mm, f/3.65 to 4.65

- lens: US6606204B2/table-2
- source: US6606204B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 51.64 to 108.43
- f_number: 3.65 to 4.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle three-group zoom lens". It
has 14 elements with spherical surfaces only. The focal length is 51.64 to 108.43 mm at f/3.65 to
4.65. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d21 | d24 |
|---|---|---|---|---|---|---|
| 1 | 51.64 | 3.65 | not given | 49.4355 | 3.2331 | 60.031199 |
| 2 | 108.43 | 4.65 | not given | 2.9686 | 42.9946 | 70.050345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.3438 | 3 | 1.805 / 35.7 | element 1 |
| 2 | 37.4335 | 9.0505 | air |  |
| 3 | 88.0061 | 3 | 1.805 / 47.5 | element 2 |
| 4 | 42.8985 | 11.1813 | air |  |
| 5 | -181.71 | 3 | 1.6512 / 58.9 | element 3 |
| 6 | 132.9246 | 3.7732 | 1.80501 / 24.7 | element 4 |
| 7 | 814.1023 | 0.1 | air |  |
| 8 | 55.1859 | 5.1352 | 1.80501 / 32.1 | element 5 |
| 9 | 104.8636 | d9 | air |  |
| 10 | 116.1086 | 4.9631 | 1.497 / 81.6 | element 6 |
| 11 | -77.1436 | 0.1 | air |  |
| 12 | 37.2374 | 8.6316 | 1.75952 / 48.6 | element 7 |
| 13 | -59.0895 | 10.489 | 1.80503 / 43.5 | element 8 |
| 14 | 20.1183 | 5.6893 | 1.497 / 81.6 | element 9 |
| 15 | 172.8369 | 2.7 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | -120.7023 | 3.6913 | 1.51103 / 52.9 | element 10 |
| 18 | -26.4439 | 11.9011 | 1.64942 / 41.3 | element 11 |
| 19 | 63.7744 | 1.1515 | air |  |
| 20 | -62425.7755 | 3.121 | 1.805 / 47.5 | element 12 |
| 21 | -44.5881 | d21 | air |  |
| 22 | -33.4901 | 1.9999 | 1.58329 / 39.8 | element 13 |
| 23 | -62.3615 | 5.3682 | 1.71611 / 55.7 | element 14 |
| 24 | -35.9284 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.64 | mm | 0.207 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 108.43 | mm | 0.434 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
