# Zoom lens, 17 elements, 31.488 to 43.168 mm, f/2.5 to 2.53

- lens: US11513325B2/example-3
- source: US11513325B2
- example: Numerical Example 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 31.488 to 43.168
- f_number: 2.5 to 2.53
- half_field_deg: 29.61 to 22.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 17 elements with spherical surfaces only. The focal
length is 31.488 to 43.168 mm at f/2.5 to 2.53, with a half field of 29.61 to 22.14 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4000 from surface 1.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d13 | d19 | d37 | d43 |
|---|---|---|---|---|---|---|---|
| 1 | 31.4881 | 2.49951 | 29.6093 | 77.094 | 2 | 16.5 | 1.010373 |
| 2 | 36.8327 | 2.50704 | 25.6352 | 44.306 | 32.3714 | 19.1165 | 1.016103 |
| 3 | 43.168 | 2.52632 | 22.1374 | 3 | 54.4914 | 24.5049 | 0.99714 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.3991 | 3.5 | 1.80518 / 25.5 | element 1 |
| 2 | 49.7852 | 8.9525 | air |  |
| 3 | 99.5808 | 10.5095 | 1.738 / 32.3 | element 2 |
| 4 | -423.5217 | 0.2 | air |  |
| 5 | 130.7178 | 2.8 | 1.48749 / 70.2 | element 3 |
| 6 | 46.5395 | 10.4768 | air |  |
| 7 | -326.4219 | 2.5 | 1.497 / 81.6 | element 4 |
| 8 | 57.9015 | 12.8074 | air |  |
| 9 | -50.1934 | 2.5 | 1.497 / 81.6 | element 5 |
| 10 | 140.3953 | 8.4902 | air |  |
| 11 | 147.8611 | 14.3505 | 1.59349 / 67 | element 6 |
| 12 | -63.205 | 15.7634 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 52.4128 | 2.7925 | 1.497 / 81.6 | element 7 |
| 15 | 64.3855 | 4.6148 | air |  |
| 16 | 155.5938 | 2.2 | 1.56732 / 42.8 | element 8 |
| 17 | 55.8277 | 1.5709 | air |  |
| 18 | 69.3515 | 7.1191 | 1.497 / 81.6 | element 9 |
| 19 | -190.6062 | d19 | air |  |
| 20 | infinity | 2.7471 | air | stop in the patent, stop |
| 21 | -66.5402 | 2 | 1.48749 / 70.2 | element 10 |
| 22 | 98.0923 | 2.828 | air |  |
| 23 | 234.451 | 3.5415 | 1.5927 / 35.4 | element 11 |
| 24 | -146.72 | 12.0798 | air |  |
| 25 | infinity | 28.9615 | air |  |
| 26 | 1899.4562 | 5.8114 | 1.5927 / 35.4 | element 12 |
| 27 | -90.8876 | 15.9604 | air |  |
| 28 | 69.4898 | 9.9546 | 1.4586 / 90.2 | element 13 |
| 29 | -154.0264 | 0.9152 | air |  |
| 30 | -240.9081 | 2.2 | 1.83481 / 42.7 | element 14 |
| 31 | 63.185 | 3.4101 | air |  |
| 32 | 132.8991 | 10.2315 | 1.437 / 95.1 | element 15 |
| 33 | -63.9689 | 1.0159 | air |  |
| 34 | -58.8959 | 2.2 | 1.738 / 32.3 | element 16 |
| 35 | -125.6459 | 0.2 | air |  |
| 36 | 86.6943 | 11.0018 | 1.4586 / 90.2 | element 17 |
| 37 | -97.3442 | d37 | air |  |
| 38 | infinity | 91 | 1.5168 / 64.2 |  |
| 39 | infinity | 1 | air |  |
| 40 | infinity | 1 | 1.47401 / 65.4 |  |
| 41 | infinity | 1 | air |  |
| 42 | infinity | 3 | 1.50847 / 61.2 |  |
| 43 | infinity | d43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.4881 | mm | 0.126 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.01081 | mm | 0.0157 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.6093 deg, position 1 | 17.35 | mm | 0.347 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 36.8327 | mm | 0.147 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01648 | mm | 0.0184 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 43.168 | mm | 0.173 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99737 | mm | 0.0216 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated 0.766534), `bf_2` (calculated 0.682512), `bf_3` (calculated
  0.538873): object is at about 4000 mm, not infinity; then the focus matches the printed BF.
