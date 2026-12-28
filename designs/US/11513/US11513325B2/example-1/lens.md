# Zoom lens, 18 elements, 26.586 to 36.326 mm, f/2.5 to 2.52

- lens: US11513325B2/example-1
- source: US11513325B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26.586 to 36.326
- f_number: 2.5 to 2.52
- half_field_deg: 33.94 to 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 18 elements with spherical surfaces only. The focal
length is 26.586 to 36.326 mm at f/2.5 to 2.52, with a half field of 33.94 to 25.8 degrees. The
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
| 1 | 26.586 | 2.4994 | 33.9358 | 84.2517 | 2 | 16.5 | 1.00903 |
| 2 | 30.9495 | 2.50721 | 29.7135 | 49.4763 | 36.4577 | 19.3592 | 1.01425 |
| 3 | 36.326 | 2.52404 | 25.7951 | 3 | 60.0946 | 25.3043 | 1.00048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.7804 | 3.5 | 1.8081 / 22.8 | element 1 |
| 2 | 53.9642 | 12.672 | air |  |
| 3 | 149.5133 | 8.0882 | 1.80518 / 25.5 | element 2 |
| 4 | -1854.881 | 2 | air |  |
| 5 | 165.8876 | 4.5888 | 1.80518 / 25.5 | element 3 |
| 6 | 446.5199 | 0.2 | air |  |
| 7 | 125.8501 | 2.8 | 1.72916 / 54.7 | element 4 |
| 8 | 45.7108 | 9.6235 | air |  |
| 9 | 586.5011 | 2.5 | 1.497 / 81.6 | element 5 |
| 10 | 54.586 | 14.0541 | air |  |
| 11 | -52.6663 | 2.5 | 1.497 / 81.6 | element 6 |
| 12 | 174.2161 | 10.4881 | air |  |
| 13 | 151.9581 | 16.8443 | 1.5168 / 64.2 | element 7 |
| 14 | -60.2478 | 22.1387 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 73.4997 | 3.6209 | 1.497 / 81.6 | element 8 |
| 17 | 124.752 | 5.3826 | air |  |
| 18 | 297.8123 | 2.2 | 1.57501 / 41.5 | element 9 |
| 19 | 72.758 | 1.6903 | air |  |
| 20 | 101.1657 | 6.477 | 1.497 / 81.6 | element 10 |
| 21 | -172.312 | d21 | air |  |
| 22 | infinity | 2.7512 | air | stop in the patent, stop |
| 23 | -69.9763 | 2 | 1.48749 / 70.2 | element 11 |
| 24 | 98.9857 | 2.3859 | air |  |
| 25 | 144.4798 | 3.6956 | 1.5927 / 35.4 | element 12 |
| 26 | -142.221 | 21.2704 | air |  |
| 27 | infinity | 30 | air |  |
| 28 | -9247.758 | 5.2234 | 1.5927 / 35.4 | element 13 |
| 29 | -100.7247 | 7.0956 | air |  |
| 30 | 74.511 | 9.5797 | 1.4586 / 90.2 | element 14 |
| 31 | -153.1681 | 1.038 | air |  |
| 32 | -220.7067 | 2.2 | 1.83481 / 42.7 | element 15 |
| 33 | 65.3885 | 2.7484 | air |  |
| 34 | 110.6561 | 10.6654 | 1.437 / 95.1 | element 16 |
| 35 | -67.9125 | 1.2535 | air |  |
| 36 | -60.1232 | 2.2 | 1.738 / 32.3 | element 17 |
| 37 | -128.2076 | 0.2 | air |  |
| 38 | 90.6134 | 11.0311 | 1.4586 / 90.2 | element 18 |
| 39 | -98.8335 | d39 | air |  |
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
| f_1 | focal length | position 1 | 26.586 | mm | 0.106 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.00903 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.9358 deg, position 1 | 17.35 | mm | 0.347 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 30.9495 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01425 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 36.326 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.00048 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |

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
- **Doubtful value** `bf_1` (calculated 0.834947): printed BF 1.00903 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `bf_2` (calculated 0.778433): printed BF 1.01425 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
- **Doubtful value** `bf_3` (calculated 0.675639): printed BF 1.00048 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
