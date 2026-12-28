# Zoom lens, 16 elements, 23.687 to 31.488 mm, f/2.5 to 2.51

- lens: US11520126B2/example-2
- source: US11520126B2
- example: Numerical Example 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.687 to 31.488
- f_number: 2.5 to 2.51
- half_field_deg: 37.02 to 29.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 16 elements with spherical surfaces only. The focal
length is 23.687 to 31.488 mm at f/2.5 to 2.51, with a half field of 37.02 to 29.12 degrees. The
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
| 1 | 23.687 | 2.49745 | 37.0165 | 94.8714 | 2 | 16.6813 | 1.00119 |
| 2 | 27.2972 | 2.49787 | 32.8899 | 58.1709 | 37.152 | 18.4297 | 1.00908 |
| 3 | 31.4875 | 2.50641 | 29.1191 | 12.084 | 62.4864 | 22.0302 | 1.00223 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.9772 | 4.5 | 1.8081 / 22.8 | element 1 |
| 2 | 56.9989 | 15.6277 | air |  |
| 3 | 130.8435 | 11.6511 | 1.84666 / 23.8 | element 2 |
| 4 | -1179.5749 | 0.2 | air |  |
| 5 | 100.0232 | 3 | 1.72916 / 54.7 | element 3 |
| 6 | 49.0034 | 12.5416 | air |  |
| 7 | 440.2276 | 2.8 | 1.55032 / 75.5 | element 4 |
| 8 | 59.0778 | 17.6251 | air |  |
| 9 | -59.1453 | 2.5 | 1.497 / 81.6 | element 5 |
| 10 | 128.3144 | 13.3701 | air |  |
| 11 | 171.2172 | 20.7145 | 1.48749 / 70.2 | element 6 |
| 12 | -60.6755 | 46.9698 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 231.6421 | 2.2 | 1.58144 / 40.7 | element 7 |
| 15 | 82.5884 | 0.2 | air |  |
| 16 | 81.6513 | 7.4883 | 1.497 / 81.6 | element 8 |
| 17 | -196.2843 | d17 | air |  |
| 18 | infinity | 2.4828 | air | stop in the patent, stop |
| 19 | -80.8016 | 2 | 1.48749 / 70.2 | element 9 |
| 20 | 87.3997 | 2.3783 | air |  |
| 21 | 120.0749 | 3.6186 | 1.5927 / 35.4 | element 10 |
| 22 | -190.2673 | 30.2129 | air |  |
| 23 | infinity | 29.9841 | air |  |
| 24 | 808.6389 | 5.6812 | 1.5927 / 35.4 | element 11 |
| 25 | -112.9964 | 7.0826 | air |  |
| 26 | 77.5226 | 10.1003 | 1.4586 / 90.2 | element 12 |
| 27 | -153.1811 | 1.046 | air |  |
| 28 | -211.5805 | 2.2 | 1.83481 / 42.7 | element 13 |
| 29 | 65.4379 | 2.5421 | air |  |
| 30 | 98.5969 | 11.6894 | 1.437 / 95.1 | element 14 |
| 31 | -71.3655 | 1.5601 | air |  |
| 32 | -60.824 | 2.2 | 1.738 / 32.3 | element 15 |
| 33 | -130.2959 | 0.2 | air |  |
| 34 | 99.9653 | 11.8806 | 1.4586 / 90.2 | element 16 |
| 35 | -92.1718 | d35 | air |  |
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
| f_1 | focal length | position 1 | 23.687 | mm | 0.0947 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.00119 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.0165 deg, position 1 | 17.35 | mm | 0.347 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 27.2972 | mm | 0.109 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.00908 | mm | 0.0136 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 31.4875 | mm | 0.126 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.00223 | mm | 0.0157 | printed | TABLE-US-00006 or the text next to it |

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
- **Doubtful value** `bf_1` (calculated 0.863064): printed BF 1.00119 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `bf_2` (calculated 0.825754): printed BF 1.00908 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
- **Doubtful value** `bf_3` (calculated 0.758398): printed BF 1.00223 is for the 4000 mm focus
  (object at 4000 mm reproduces it to 0.0005); the value compared is for an infinite object.
