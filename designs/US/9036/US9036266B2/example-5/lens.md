# Zoom lens, 16 elements, 1 to 1.29 mm, f/2 to 2.6

- lens: US9036266B2/example-5
- source: US9036266B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.29
- f_number: 2 to 2.6
- half_field_deg: 38.4 to 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens for projection and projection-type
display apparatus". It has 16 elements with spherical surfaces only. The focal length is 1 to 1.29
mm at f/2 to 2.6, with a half field of 38.4 to 31.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 122.35 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d16 | d18 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 38.4 | 0.753 | 2.976 | 0.112 | 0.079 |
| 2 | 1.19 | 2.41 | 33.5 | 0.295 | 2.384 | 0.936 | 0.305 |
| 3 | 1.29 | 2.6 | 31.3 | 0.126 | 2.051 | 1.324 | 0.419 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.93 | 0.557 | 1.7725 / 49.6 | element 1 |
| 2 | 10.295 | 0.01 | air |  |
| 3 | 3.09 | 0.112 | 1.7725 / 49.6 | element 2 |
| 4 | 1.573 | 0.542 | air |  |
| 5 | 5.077 | 0.107 | 1.804 / 46.57 | element 3 |
| 6 | 1.97 | 0.512 | air |  |
| 7 | -4.564 | 0.087 | 1.8467 / 23.78 | element 4 |
| 8 | 4.215 | 0.741 | air |  |
| 9 | -2.726 | 0.097 | 1.64 / 60.08 | element 5 |
| 10 | -5.966 | 0.079 | air |  |
| 11 | -3.921 | 0.493 | 1.5174 / 52.43 | element 6 |
| 12 | -2.247 | d12 | air |  |
| 13 | -979.029 | 0.252 | 1.738 / 32.26 | element 7 |
| 14 | -5.717 | 0.01 | air |  |
| 15 | 3.855 | 0.285 | 1.7995 / 42.22 | element 8 |
| 16 | 26.468 | d16 | air |  |
| 17 | 6.194 | 0.145 | 1.4875 / 70.23 | element 9 |
| 18 | -7.921 | d18 | air |  |
| 19 | 2.223 | 0.297 | 1.54 / 59.46 | element 10 |
| 20 | -1.707 | 0.075 | 1.6398 / 34.46 | element 11 |
| 21 | 1.567 | 0.145 | air |  |
| 22 | -127.302 | 0.16 | 1.6779 / 55.34 | element 12 |
| 23 | -3.353 | 0.127 | air |  |
| 24 | -1.299 | 0.069 | 1.7995 / 42.22 | element 13 |
| 25 | 3.932 | 0.351 | 1.497 / 81.54 | element 14 |
| 26 | -1.89 | 0.01 | air |  |
| 27 | 7.468 | 0.459 | 1.5891 / 61.14 | element 15 |
| 28 | -1.832 | d28 | air |  |
| 29 | 4.858 | 0.3 | 1.5638 / 60.67 | element 16 |
| 30 | -6.724 | 0.919 | air |  |
| 31 | infinity | 1.531 | 1.5168 / 64.2 |  |
| 32 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.93 | mm | 0.00772 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 1.19 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.93 | mm | 0.00772 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 1.29 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.93 | mm | 0.00772 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field,
  thicknesses, distance to the image, object distance.
- Spaces and angles of view are those of Table 14 (projection distance 122.350); the image is at the
  rear of the plate, where the printed back focus of 1.93 holds.
- **Doubtful value** `bf_1` (calculated 1.91943): the printed Bf 1.93 is for the projection distance
  of 122.35 (0.919 + 1.531/1.5168 = 1.928); the value calculated for an object at infinity is 1.919.
- **Doubtful value** `bf_2` (calculated 1.91539): the printed Bf 1.93 is for the projection distance
  of 122.35 (0.919 + 1.531/1.5168 = 1.928); the value calculated for an object at infinity is 1.915.
- **Doubtful value** `bf_3` (calculated 1.91319): the printed Bf 1.93 is for the projection distance
  of 122.35 (0.919 + 1.531/1.5168 = 1.928); the value calculated for an object at infinity is 1.913.
