# Zoom lens, 19 elements, 81.6 to 392 mm, f/4.6 to 5.8

- lens: US9176307B2/example-3
- source: US9176307B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 19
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
for manufacturing zoom lens system". It has 19 elements with spherical surfaces only. The focal
length is 81.6 to 392 mm at f/4.6 to 5.8, with a half field of 15.3 to 3.1 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d20 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | 4.6 | 15.3 | 5.0373 | 81.4597 | 15.7565 | 20.3376 | 64.993995 |
| 2 | 200 | 4.8 | 6.05 | 26.0405 | 37.7472 | 34.4194 | 6.4059 | 82.864761 |
| 3 | 392 | 5.8 | 3.1 | 34.5903 | 2 | 30.5155 | 2 | 117.959909 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.8502 | 3.3 | 1.79952 / 42.1 | element 1 |
| 2 | 65.7614 | 10.3 | 1.49782 / 82.6 | element 2 |
| 3 | 461.9657 | 0.1 | air |  |
| 4 | 219.2034 | 5 | 1.49782 / 82.6 | element 3 |
| 5 | -682.7306 | 0.1 | air |  |
| 6 | 100.7146 | 3 | 1.84666 / 23.8 | element 4 |
| 7 | 72.6863 | 6.3 | 1.59319 / 67.9 | element 5 |
| 8 | 223.1238 | d8 | air |  |
| 9 | 454.6325 | 2 | 1.7725 / 49.6 | element 6 |
| 10 | 62.1215 | 4.4 | air |  |
| 11 | -116.1137 | 2 | 1.755 / 52.3 | element 7 |
| 12 | 54.3078 | 5.3 | 1.80809 / 22.7 | element 8 |
| 13 | -199.2381 | 1.9 | air |  |
| 14 | -68.8551 | 2 | 1.816 / 46.6 | element 9 |
| 15 | 4047.5114 | d15 | air |  |
| 16 | 265.93 | 4.7 | 1.72 / 43.6 | element 10 |
| 17 | -98.1908 | 0.2 | air |  |
| 18 | 496.8226 | 7 | 1.603 / 65.4 | element 11 |
| 19 | -68.7179 | 2 | 1.84666 / 23.8 | element 12 |
| 20 | -256.9321 | d20 | air |  |
| 21 | -97.1763 | 2 | 1.834 / 37.2 | element 13 |
| 22 | -66.4692 | 1.8 | 1.7725 / 49.6 | element 14 |
| 23 | -236.7733 | 3 | air |  |
| 24 | infinity | d24 | air | stop |
| 25 | 33.0102 | 4 | 1.804 / 46.6 | element 15 |
| 26 | 66.4615 | 15.4 | air |  |
| 27 | 89.2303 | 1.3 | 1.68893 / 31.2 | element 16 |
| 28 | 18.9449 | 14 | 1.48749 / 70.3 | element 17 |
| 29 | -52.5904 | 5.2 | air |  |
| 30 | -30.836 | 1.5 | 1.816 / 46.6 | element 18 |
| 31 | 36.0629 | 4.7 | 1.80518 / 25.5 | element 19 |
| 32 | -97.4474 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.0107 | mm | 0.26 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 82.9888 | mm | 0.332 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 118.496 | mm | 0.474 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 117.96). The
  patent means something else, or the number was misread.
