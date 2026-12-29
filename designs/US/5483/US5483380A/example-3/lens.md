# Zoom lens, 9 elements, 28.51 to 60 mm, f/3.58 to 7.53

- lens: US5483380A/example-3
- source: US5483380A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.51 to 60
- f_number: 3.58 to 7.53
- half_field_deg: 37.12 to 20.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system having high zoom
ratio and wide view angle". It has 9 elements with spherical surfaces only. The focal length is
28.51 to 60 mm at f/3.58 to 7.53, with a half field of 37.12 to 20.09 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.51 | 3.58 | 37.12 | 9.082 | 5.308845 |
| 2 | 40 | 5.02 | 28.84 | 4.927 | 16.23047 |
| 3 | 60 | 7.53 | 20.09 | 1.491 | 35.239522 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.388 | 1.32 | 1.65844 / 50.86 | element 1 |
| 2 | -156.695 | 1.8 | air |  |
| 3 | 19.75 | 2.94 | 1.60342 / 38.01 | element 2 |
| 4 | -146.97 | 1.72 | air |  |
| 5 | -15.786 | 1.22 | 1.801 / 34.97 | element 3 |
| 6 | 35.907 | 0.11 | air |  |
| 7 | 41.019 | 4.42 | 1.58913 / 61.18 | element 4 |
| 8 | -13.393 | 0.1 | air |  |
| 9 | 18.228 | 3.8 | 1.57099 / 50.8 | element 5 |
| 10 | -11.757 | 1.2 | 1.7859 / 44.18 | element 6 |
| 11 | -34.27 | 0.8 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -49.372 | 3.3 | 1.6393 / 44.88 | element 7 |
| 14 | -12.43 | 0.1 | air |  |
| 15 | -15.452 | 1.2 | 1.65844 / 50.86 | element 8 |
| 16 | -152.47 | 4.94 | air |  |
| 17 | -9.446 | 1.8 | 1.6968 / 55.52 | element 9 |
| 18 | -31.784 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.51 | mm | 0.114 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.31 | mm | 0.0212 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.23 | mm | 0.0649 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.24 | mm | 0.141 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
