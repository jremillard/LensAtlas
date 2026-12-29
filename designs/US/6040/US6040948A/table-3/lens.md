# Zoom lens, 10 elements, 100 to 153.85 mm, f/4.63 to 7.13

- lens: US6040948A/table-3
- source: US6040948A
- example: Table 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 153.85
- f_number: 4.63 to 7.13
- half_field_deg: 2.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens having a first
positive refracting lens group, a second positive refracting lens group and a third negative
refracting lens group". It has 10 elements with spherical surfaces only. The focal length is 100 to
153.85 mm at f/4.63 to 7.13, with a half field of 2.44 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d13 | d21 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.63 | 2.44 | 3.51 | 16.98 | 19.266123 |
| 2 | 153.85 | 7.13 | not given | 5.26 | 2.03 | 69.193974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.2086 | 3.74 | 1.76715 / 43.5 | element 1 |
| 2 | 74.8365 | 4.52 | air |  |
| 3 | -54.8957 | 2.63 | 1.80501 / 47.4 | element 2 |
| 4 | 356.2013 | 6.82 | air |  |
| 5 | -315.7873 | 4.03 | 1.55371 / 61.7 | element 3 |
| 6 | -90.1703 | 0.18 | air |  |
| 7 | 51.6415 | 1.93 | 1.805 / 31.3 | element 4 |
| 8 | 30.9629 | 0.27 | air |  |
| 9 | 33.958 | 8.04 | 1.57392 / 58.3 | element 5 |
| 10 | -62.9161 | d10 | air |  |
| 11 | infinity | 5.08 | air | stop |
| 12 | 175.2599 | 9.35 | 1.51408 / 64.4 | element 6 |
| 13 | -433.2712 | d13 | air |  |
| 14 | -104.9397 | 9.36 | 1.52586 / 60 | element 7 |
| 15 | -34.8728 | 5.16 | air |  |
| 16 | -34.0584 | 4.34 | 1.72489 / 53 | element 8 |
| 17 | -176.5921 | 9.04 | air |  |
| 18 | -37.069 | 4.12 | 1.76936 / 51 | element 9 |
| 19 | -116.534 | 0.26 | air |  |
| 20 | -145.8484 | 5.94 | 1.80501 / 24.7 | element 10 |
| 21 | -92.0436 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 153.85 | mm | 0.615 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
