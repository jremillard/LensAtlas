# Zoom lens, 16 elements, 23.687 to 31.487 mm, f/2.5 to 2.51

- lens: US11513325B2/example-2
- source: US11513325B2
- example: Numerical Example 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.687 to 31.487
- f_number: 2.5 to 2.51
- half_field_deg: 37.02 to 29.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 16 elements with spherical surfaces only. The focal
length is 23.687 to 31.487 mm at f/2.5 to 2.51, with a half field of 37.02 to 29.12 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4000 from surface 1.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d17 | d35 | d41 |
|---|---|---|---|---|---|---|---|
| 1 | 23.6871 | 2.49959 | 37.0162 | 94.8321 | 2 | 16.6111 | 1.00131 |
| 2 | 27.2973 | 2.50085 | 32.8897 | 58.1504 | 37.1341 | 18.3587 | 1.0092 |
| 3 | 31.4874 | 2.50838 | 29.1191 | 12.0921 | 62.4686 | 21.9582 | 1.00238 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.8319 | 4.5 | 1.8081 / 22.8 | element 1 |
| 2 | 57.0004 | 15.6728 | air |  |
| 3 | 131.4531 | 11.6189 | 1.84666 / 23.8 | element 2 |
| 4 | -1168.1299 | 0.2 | air |  |
| 5 | 99.6654 | 3 | 1.72916 / 54.7 | element 3 |
| 6 | 49.0299 | 12.5432 | air |  |
| 7 | 443.0048 | 2.8 | 1.55032 / 75.5 | element 4 |
| 8 | 58.9824 | 17.6327 | air |  |
| 9 | -59.1546 | 2.5 | 1.497 / 81.6 | element 5 |
| 10 | 128.2744 | 13.3703 | air |  |
| 11 | 171.1404 | 20.7047 | 1.48749 / 70.2 | element 6 |
| 12 | -60.6769 | 46.9739 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 231.5672 | 2.2 | 1.58144 / 40.7 | element 7 |
| 15 | 82.5734 | 0.2 | air |  |
| 16 | 81.6331 | 7.4888 | 1.497 / 81.6 | element 8 |
| 17 | -196.1965 | d17 | air |  |
| 18 | infinity | 2.4822 | air | stop in the patent, stop |
| 19 | -80.8311 | 2 | 1.48749 / 70.2 | element 9 |
| 20 | 87.3754 | 2.3827 | air |  |
| 21 | 120.3688 | 3.6162 | 1.5927 / 35.4 | element 10 |
| 22 | -189.7762 | 30.2202 | air |  |
| 23 | infinity | 29.9914 | air |  |
| 24 | 837.2777 | 5.6728 | 1.5927 / 35.4 | element 11 |
| 25 | -112.7594 | 7.1869 | air |  |
| 26 | 77.2582 | 10.1338 | 1.4586 / 90.2 | element 12 |
| 27 | -153.0545 | 1.0237 | air |  |
| 28 | -213.7415 | 2.2 | 1.83481 / 42.7 | element 13 |
| 29 | 65.3217 | 2.5374 | air |  |
| 30 | 98.1732 | 11.6897 | 1.437 / 95.1 | element 14 |
| 31 | -71.594 | 1.5633 | air |  |
| 32 | -60.9547 | 2.2 | 1.738 / 32.3 | element 15 |
| 33 | -130.9828 | 0.2 | air |  |
| 34 | 99.8837 | 11.8512 | 1.4586 / 90.2 | element 16 |
| 35 | -92.5572 | d35 | air |  |
| 36 | infinity | 91 | 1.5168 / 64.2 |  |
| 37 | infinity | 1 | air |  |
| 38 | infinity | 1 | 1.47401 / 65.4 |  |
| 39 | infinity | 1 | air |  |
| 40 | infinity | 3 | 1.50847 / 61.2 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.6871 | mm | 0.0947 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.00131 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.0162 deg, position 1 | 17.35 | mm | 0.347 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 27.2973 | mm | 0.109 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0092 | mm | 0.0136 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 31.4874 | mm | 0.126 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.00238 | mm | 0.0157 | printed | TABLE-US-00006 or the text next to it |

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
- **Doubtful value** `bf_1` (calculated 0.863188): printed BF 1.00131 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `bf_2` (calculated 0.825876): printed BF 1.0092 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
- **Doubtful value** `bf_3` (calculated 0.758553): printed BF 1.00238 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
