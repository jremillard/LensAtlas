# Zoom lens, 18 elements, 81.6 to 392 mm, f/4.6 to 5.8

- lens: US9176307B2/example-2
- source: US9176307B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.6 to 392
- f_number: 4.6 to 5.8
- half_field_deg: 15.3 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for manufacturing zoom lens system". It has 18 elements with spherical surfaces only. The focal
length is 81.6 to 392 mm at f/4.6 to 5.8, with a half field of 15.3 to 3.1 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d18 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | 4.6 | 15.3 | 4.9581 | 80.4033 | 15.8892 | 21.3886 | 66.550689 |
| 2 | 200 | 4.8 | 6.05 | 26.3218 | 37.3598 | 34.3003 | 7.0919 | 84.165759 |
| 3 | 392 | 5.8 | 3.1 | 34.9568 | 2 | 30.3362 | 2 | 120.054723 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.3109 | 3.3 | 1.79952 / 42.1 | element 1 |
| 2 | 64.9396 | 13.3 | 1.49782 / 82.6 | element 2 |
| 3 | -396.6101 | 0.1 | air |  |
| 4 | 91.4065 | 3 | 1.84666 / 23.8 | element 3 |
| 5 | 67.3855 | 6.9 | 1.59319 / 67.9 | element 4 |
| 6 | 226.2386 | d6 | air |  |
| 7 | 289.4312 | 2 | 1.7725 / 49.6 | element 5 |
| 8 | 59.5668 | 4.4 | air |  |
| 9 | -109.2759 | 2 | 1.755 / 52.3 | element 6 |
| 10 | 53.9405 | 5.4 | 1.80809 / 22.7 | element 7 |
| 11 | -193.3459 | 1.9 | air |  |
| 12 | -68.172 | 2 | 1.816 / 46.6 | element 8 |
| 13 | 3004.7073 | d13 | air |  |
| 14 | 272.5667 | 4.7 | 1.72 / 43.6 | element 9 |
| 15 | -97.9868 | 0.2 | air |  |
| 16 | 349.435 | 7 | 1.603 / 65.4 | element 10 |
| 17 | -70.7966 | 2 | 1.84666 / 23.8 | element 11 |
| 18 | -296.8721 | d18 | air |  |
| 19 | -100.973 | 2 | 1.834 / 37.2 | element 12 |
| 20 | -66.4844 | 1.8 | 1.7725 / 49.6 | element 13 |
| 21 | -319.2856 | 3 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | 33.4163 | 4 | 1.804 / 46.6 | element 14 |
| 24 | 69.6041 | 15.3 | air |  |
| 25 | 87.7229 | 1.3 | 1.68893 / 31.2 | element 15 |
| 26 | 19.0435 | 14 | 1.48749 / 70.3 | element 16 |
| 27 | -54.4058 | 5.3 | air |  |
| 28 | -31.0254 | 1.5 | 1.816 / 46.6 | element 17 |
| 29 | 37.8341 | 4.5 | 1.80518 / 25.5 | element 18 |
| 30 | -92.5488 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 66.4915 | mm | 0.266 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 84.0567 | mm | 0.336 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 119.8377 | mm | 0.479 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
