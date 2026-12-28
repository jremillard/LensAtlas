# Zoom lens, 18 elements, 26.589 to 36.328 mm, f/2.5 to 2.52

- lens: US11520126B2/example-1
- source: US11520126B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26.589 to 36.328
- f_number: 2.5 to 2.52
- half_field_deg: 33.93 to 25.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 18 elements with spherical surfaces only. The focal
length is 26.589 to 36.328 mm at f/2.5 to 2.52, with a half field of 33.93 to 25.79 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4000 from surface 1.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d15 | d21 | d39 | d45 |
|---|---|---|---|---|---|---|---|
| 1 | 26.5886 | 2.49783 | 33.9321 | 84.6241 | 2 | 16.5 | 1.00963 |
| 2 | 30.9499 | 2.5055 | 29.7108 | 49.7399 | 36.8497 | 19.4102 | 1.01451 |
| 3 | 36.3282 | 2.52219 | 25.7932 | 3 | 60.4583 | 25.4457 | 1.00075 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.663 | 3.5 | 1.8081 / 22.8 | element 1 |
| 2 | 54.1071 | 12.7337 | air |  |
| 3 | 152.4707 | 8.089 | 1.80518 / 25.5 | element 2 |
| 4 | -1497.1001 | 2 | air |  |
| 5 | 164.5447 | 4.5052 | 1.80518 / 25.5 | element 3 |
| 6 | 416.579 | 0.2 | air |  |
| 7 | 124.6884 | 2.8 | 1.72916 / 54.7 | element 4 |
| 8 | 45.9959 | 9.6015 | air |  |
| 9 | 624.8417 | 2.5 | 1.497 / 81.6 | element 5 |
| 10 | 54.2382 | 14.0675 | air |  |
| 11 | -52.7361 | 2.5 | 1.497 / 81.6 | element 6 |
| 12 | 174.3652 | 10.6469 | air |  |
| 13 | 152.8205 | 16.7399 | 1.5168 / 64.2 | element 7 |
| 14 | -60.476 | 21.4025 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 75.1465 | 3.6084 | 1.497 / 81.6 | element 8 |
| 17 | 128.535 | 5.9465 | air |  |
| 18 | 312.1053 | 2.2 | 1.57501 / 41.5 | element 9 |
| 19 | 73.7892 | 1.6418 | air |  |
| 20 | 101.4408 | 6.4896 | 1.497 / 81.6 | element 10 |
| 21 | -171.8468 | d21 | air |  |
| 22 | infinity | 2.7562 | air | stop in the patent, stop |
| 23 | -70.1168 | 2 | 1.48749 / 70.2 | element 11 |
| 24 | 99.2968 | 2.3375 | air |  |
| 25 | 139.5027 | 3.7542 | 1.5927 / 35.4 | element 12 |
| 26 | -142.4033 | 21.8059 | air |  |
| 27 | infinity | 30 | air |  |
| 28 | -8897.3785 | 5.1483 | 1.5927 / 35.4 | element 13 |
| 29 | -102.6414 | 6.2548 | air |  |
| 30 | 75.037 | 9.5138 | 1.4586 / 90.2 | element 14 |
| 31 | -153.2356 | 1.0425 | air |  |
| 32 | -220.5178 | 2.2 | 1.83481 / 42.7 | element 15 |
| 33 | 65.6246 | 2.6883 | air |  |
| 34 | 109.4273 | 10.6628 | 1.437 / 95.1 | element 16 |
| 35 | -68.2481 | 1.2849 | air |  |
| 36 | -60.0868 | 2.2 | 1.738 / 32.3 | element 17 |
| 37 | -126.9391 | 0.2 | air |  |
| 38 | 91.0618 | 10.9781 | 1.4586 / 90.2 | element 18 |
| 39 | -98.9377 | d39 | air |  |
| 40 | infinity | 91 | 1.5168 / 64.2 |  |
| 41 | infinity | 1 | air |  |
| 42 | infinity | 1 | 1.47401 / 65.4 |  |
| 43 | infinity | 1 | air |  |
| 44 | infinity | 3 | 1.50847 / 61.2 |  |
| 45 | infinity | d45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.5886 | mm | 0.106 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.00963 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.9321 deg, position 1 | 17.35 | mm | 0.347 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 30.9499 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01451 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 36.3282 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.00075 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- The table prints OBJECT PLANE ∞, but the printed spacings and BF are those of the lens focused at
  4000 mm, the state the text gives for the aberration diagrams; with an infinite object the image
  would not reach the printed BF.
- **Doubtful value** `bf_1` (calculated 0.835518): printed BF 1.00963 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `bf_2` (calculated 0.778696): printed BF 1.01451 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
- **Doubtful value** `bf_3` (calculated 0.675872): printed BF 1.00075 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
