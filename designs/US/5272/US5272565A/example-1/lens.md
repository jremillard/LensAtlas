# Zoom lens, 15 elements, 36 to 131 mm, f/4.6 to 5.84

- lens: US5272565A/example-1
- source: US5272565A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.6 to 5.84
- half_field_deg: 31 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 36 to 131 mm at f/4.6 to 5.84, with a
half field of 31 to 9.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d28 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 31 | 1.928 | 17.257 | 1 | 5.988679 |
| 2 | 69 | 5.2 | 17.41 | 7.881 | 8.266 | 13.886 | 6.008227 |
| 3 | 131 | 5.84 | 9.38 | 16.596 | 1 | 29.268 | 5.979521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 924.312 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 77.7283 | 5.426 | 1.60311 / 60.7 | element 2 |
| 3 | -86.7767 | 0.15 | air |  |
| 4 | 30.0958 | 3.2 | 1.48749 / 70.2 | element 3 |
| 5 | 57.381 | d5 | air |  |
| 6 | 102.2763 | 1.38 | 1.7725 / 49.66 | element 4 |
| 7 | 32.4147 | 2.7568 | air |  |
| 8 | -32.6678 | 1 | 1.8061 / 40.95 | element 5 |
| 9 | 30.7027 | 1.2461 | air |  |
| 10 | 35.0644 | 4.2944 | 1.80518 / 25.43 | element 6 |
| 11 | -25.552 | 1 | 1.79952 / 42.24 | element 7 |
| 12 | 735.5813 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 29.4461 | 4.1909 | 1.618 / 63.38 | element 8 |
| 15 | -56.908 | 0.15 | air |  |
| 16 | 46.8329 | 2.5857 | 1.48749 / 70.2 | element 9 |
| 17 | -880.8594 | 0.15 | air |  |
| 18 | 26.2788 | 3.4747 | 1.48749 / 70.2 | element 10 |
| 19 | -104.1886 | 0.4296 | air |  |
| 20 | -47.8546 | 1 | 1.84666 / 23.88 | element 11 |
| 21 | 72.4424 | 1 | air |  |
| 22 | infinity | 21.9943 | 1.51633 / 64.15 |  |
| 23 | infinity | 1.01 | air |  |
| 24 | 77.1194 | 5.9868 | 1.5927 / 35.29 | element 12 |
| 25 | -15.8724 | 1.04 | 1.804 / 46.57 | element 13 |
| 26 | -89.3567 | 4.4462 | air |  |
| 27 | -14.0563 | 2.0305 | 1.79952 / 42.24 | element 14 |
| 28 | -41.5516 | d28 | air |  |
| 29 | 198.9021 | 5.8747 | 1.48749 / 70.2 | element 15 |
| 30 | -64.1801 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 69 | mm | 0.276 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 25 is printed as -51.8724 and taken as -15.8724. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
