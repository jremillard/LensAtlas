# Zoom lens, 16 elements, 72.002 to 291.564 mm, f/4.53 to 5.89

- lens: US9759898B2/example-4
- source: US9759898B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.002 to 291.564
- f_number: 4.53 to 5.89
- half_field_deg: 6.66 to 1.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 16 elements with spherical surfaces only.
The focal length is 72.002 to 291.564 mm at f/4.53 to 5.89, with a half field of 6.66 to 1.63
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
| 1 | 72.00198 | 4.53 | 6.655 | 10.3241 | 37.6191 | 4.4565 | 34.514301 |
| 2 | 134.90087 | 5.17 | 3.525 | 28.7059 | 23.8012 | 9.1277 | 36.58819 |
| 3 | 291.564 | 5.89 | 1.63 | 35.0912 | 3.0598 | 11.4585 | 63.495231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.9217 | 6.298 | 1.603 / 65.44 | element 1 |
| 2 | 199.3121 | 0.1 | air |  |
| 3 | 61.8016 | 2 | 1.834 / 37.18 | element 2 |
| 4 | 34.3348 | 10.4962 | 1.437 / 95 | element 3 |
| 5 | 16937.455 | d5 | air |  |
| 6 | -156.57 | 1.2231 | 1.618 / 63.34 | element 4 |
| 7 | 20.34 | 4.2449 | 1.84666 / 23.8 | element 5 |
| 8 | 33.0433 | 3.7825 | air |  |
| 9 | -36.7097 | 1.1 | 1.59319 / 67.9 | element 6 |
| 10 | 193.9897 | d10 | air |  |
| 11 | 122.8024 | 3.2464 | 1.603 / 65.44 | element 7 |
| 12 | -60.9498 | d12 | air |  |
| 13 | 32.7143 | 4.1543 | 1.48749 / 70.31 | element 8 |
| 14 | -266.5768 | 0.1 | air |  |
| 15 | 32.5811 | 4.7013 | 1.54814 / 45.51 | element 9 |
| 16 | -62.0598 | 1.1333 | 1.90265 / 35.73 | element 10 |
| 17 | 16.5723 | 5.5149 | 1.59319 / 67.9 | element 11 |
| 18 | -229.1006 | 2 | air |  |
| 19 | -186.6144 | 0.9 | 1.7725 / 49.62 | element 12 |
| 20 | 19.269 | 2.9239 | 1.90265 / 35.73 | element 13 |
| 21 | 44.2491 | 13.4791 | air |  |
| 22 | infinity | 1 | air | stop |
| 23 | 78.398 | 3.4724 | 1.51742 / 52.2 | element 14 |
| 24 | -28.4974 | 12.23 | air |  |
| 25 | -26.0621 | 1 | 1.804 / 46.6 | element 15 |
| 26 | 27.9501 | 2.0978 | 1.68893 / 31.16 | element 16 |
| 27 | -80.507 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.00198 | mm | 0.288 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.5143 | mm | 0.138 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 134.90087 | mm | 0.54 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.58819 | mm | 0.146 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 291.564 | mm | 1.17 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.49523 | mm | 0.254 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
