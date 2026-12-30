# Zoom lens, 16 elements, 72.004 to 291.568 mm, f/4.55 to 5.87

- lens: US9759898B2/example-2
- source: US9759898B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.004 to 291.568
- f_number: 4.55 to 5.87
- half_field_deg: 6.65 to 1.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 16 elements with spherical surfaces only.
The focal length is 72.004 to 291.568 mm at f/4.55 to 5.87, with a half field of 6.65 to 1.63
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 72.00407 | 4.55 | 6.65 | 8.0314 | 40.2381 | 4.7075 | 34.754443 |
| 2 | 134.90005 | 5.34 | 3.525 | 31.6021 | 25.8391 | 9.8886 | 34.938365 |
| 3 | 291.56827 | 5.87 | 1.63 | 38.9592 | 3.6264 | 11.6821 | 62.431409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.1087 | 5.2305 | 1.618 / 63.34 | element 1 |
| 2 | 268.6642 | 0.1221 | air |  |
| 3 | 76.5477 | 2 | 1.79504 / 28.69 | element 2 |
| 4 | 47.2802 | 8.2501 | 1.437 / 95 | element 3 |
| 5 | -24087.04 | d5 | air |  |
| 6 | -183.2152 | 1.1277 | 1.6968 / 55.52 | element 4 |
| 7 | 23.239 | 5.0111 | 1.84666 / 23.8 | element 5 |
| 8 | 57.0655 | 2.7909 | air |  |
| 9 | -52.6633 | 1.1 | 1.7725 / 49.62 | element 6 |
| 10 | 120.6312 | d10 | air |  |
| 11 | 103.5565 | 3.4005 | 1.618 / 63.34 | element 7 |
| 12 | -74.9649 | d12 | air |  |
| 13 | 44.0714 | 3.2467 | 1.59319 / 67.9 | element 8 |
| 14 | 1062.4861 | 3.5458 | air |  |
| 15 | 34.8256 | 4.0355 | 1.603 / 65.44 | element 9 |
| 16 | -137.843 | 1.2818 | 1.95 / 29.37 | element 10 |
| 17 | 27.2979 | 3.8384 | 1.59319 / 67.9 | element 11 |
| 18 | -368.7874 | 2 | air |  |
| 19 | -161.6023 | 1.1 | 1.6968 / 55.52 | element 12 |
| 20 | 18.2886 | 2.7858 | 1.90265 / 35.73 | element 13 |
| 21 | 31.9177 | 16.0981 | air |  |
| 22 | infinity | 1 | air | stop |
| 23 | 41.9893 | 2 | 1.80518 / 25.45 | element 14 |
| 24 | 148.519 | 12.76 | air |  |
| 25 | 38.5732 | 3.2895 | 1.60342 / 38.03 | element 15 |
| 26 | -25.6847 | 1 | 1.83481 / 42.73 | element 16 |
| 27 | 37.7248 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.00407 | mm | 0.288 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.75444 | mm | 0.139 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 134.90005 | mm | 0.54 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.93836 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 291.56827 | mm | 1.17 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.43141 | mm | 0.25 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
