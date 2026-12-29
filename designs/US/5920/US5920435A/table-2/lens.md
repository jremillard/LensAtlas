# Zoom lens, 21 elements, 103 to 291 mm, f/4.42 to 5.75

- lens: US5920435A/table-2
- source: US5920435A
- example: Table 2, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 291
- f_number: 4.42 to 5.75
- half_field_deg: 11.45 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 21 elements with spherical
surfaces only. The focal length is 103 to 291 mm at f/4.42 to 5.75, with a half field of 11.45 to
4.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d19 | d24 | d39 |
|---|---|---|---|---|---|---|
| 1 | 103 | 4.42 | 11.45 | 2.8628 | 54.7331 | 64.15158 |
| 2 | 180 | 4.87 | 6.6 | 20.3587 | 28.0038 | 73.385745 |
| 3 | 291 | 5.75 | 4.15 | 27.8294 | 2.4114 | 91.508733 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.3833 | 2.5 | 1.86074 / 23.01 | element 1 |
| 2 | 74.7234 | 2.0616 | air |  |
| 3 | 103.7676 | 10.101 | 1.74 / 28.19 | element 2 |
| 4 | -117.3133 | 8.57 | air |  |
| 5 | -416.6663 | 1.8 | 1.67025 / 57.53 | element 3 |
| 6 | 100.7133 | 9.3818 | air |  |
| 7 | -54.6651 | 1.8 | 1.713 / 53.93 | element 4 |
| 8 | -786.3826 | 0.1 | air |  |
| 9 | 204.06 | 3.3528 | 1.86074 / 23.01 | element 5 |
| 10 | 892.5335 | 2 | air |  |
| 11 | 227.4791 | 6.6286 | 1.80411 / 46.54 | element 6 |
| 12 | -130.5874 | 0.1 | air |  |
| 13 | 127.5199 | 1.8 | 1.86074 / 23.01 | element 7 |
| 14 | 56.3193 | 9.8744 | 1.49782 / 82.52 | element 8 |
| 15 | -331.0902 | 0.1 | air |  |
| 16 | 144.6848 | 4.4213 | 1.49782 / 82.52 | element 9 |
| 17 | 7715.2325 | 0.1 | air |  |
| 18 | 113.8541 | 4.6776 | 1.49782 / 82.52 | element 10 |
| 19 | 1014.1073 | d19 | air |  |
| 20 | -270.8368 | 1.8 | 1.80454 / 39.61 | element 11 |
| 21 | 28.826 | 6.5396 | 1.86074 / 23.01 | element 12 |
| 22 | 90.5561 | 3.7961 | air |  |
| 23 | -88.4184 | 1.8 | 1.80411 / 46.54 | element 13 |
| 24 | 391.6283 | d24 | air |  |
| 25 | infinity | 1 | air | stop |
| 26 | 119.7663 | 4.6332 | 1.744 / 45 | element 14 |
| 27 | -148.0246 | 0.1 | air |  |
| 28 | 54.6985 | 7.7566 | 1.48749 / 70.41 | element 15 |
| 29 | -63.6645 | 1.8 | 1.86074 / 23.01 | element 16 |
| 30 | 437.2122 | 0.1 | air |  |
| 31 | 27.3174 | 7.7335 | 1.52944 / 51.66 | element 17 |
| 32 | 401.5286 | 2.1415 | air |  |
| 33 | 65.8655 | 1.8 | 1.80411 / 46.54 | element 18 |
| 34 | 28.8881 | 18.7121 | air |  |
| 35 | 129.1625 | 4.0621 | 1.73038 / 25.48 | element 19 |
| 36 | -50.1532 | 1.6282 | air |  |
| 37 | -26.5763 | 1.8 | 1.80411 / 46.54 | element 20 |
| 38 | 25.0964 | 5.7247 | 1.59507 / 35.51 | element 21 |
| 39 | -158.4348 | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 180 | mm | 0.72 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 291 | mm | 1.16 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
