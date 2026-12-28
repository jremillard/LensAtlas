# Zoom lens, 17 elements, 31.489 to 43.168 mm, f/2.5 to 2.52

- lens: US11520126B2/example-3
- source: US11520126B2
- example: Numerical Example 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 31.489 to 43.168
- f_number: 2.5 to 2.52
- half_field_deg: 29.61 to 22.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 17 elements with spherical surfaces only. The focal
length is 31.489 to 43.168 mm at f/2.5 to 2.52, with a half field of 29.61 to 22.14 degrees. The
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
| 1 | 31.4887 | 2.49826 | 29.6087 | 77.0039 | 2 | 16.5 | 1.010344 |
| 2 | 36.8333 | 2.50535 | 25.6348 | 44.2524 | 32.3352 | 19.1162 | 1.016207 |
| 3 | 43.1684 | 2.52409 | 22.1372 | 3 | 54.4314 | 24.5036 | 0.997219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.1821 | 3.5 | 1.80518 / 25.5 | element 1 |
| 2 | 49.7563 | 8.9741 | air |  |
| 3 | 99.6106 | 10.5089 | 1.738 / 32.3 | element 2 |
| 4 | -424.4085 | 0.2 | air |  |
| 5 | 131.9608 | 2.8 | 1.48749 / 70.2 | element 3 |
| 6 | 46.5436 | 10.4819 | air |  |
| 7 | -328.5134 | 2.5 | 1.497 / 81.6 | element 4 |
| 8 | 58.1735 | 12.8111 | air |  |
| 9 | -50.1645 | 2.5 | 1.497 / 81.6 | element 5 |
| 10 | 140.7202 | 8.5101 | air |  |
| 11 | 148.3983 | 14.1515 | 1.59349 / 67 | element 6 |
| 12 | -63.1343 | 15.9163 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 52.3712 | 2.7844 | 1.497 / 81.6 | element 7 |
| 15 | 64.2427 | 4.6203 | air |  |
| 16 | 155.4122 | 2.2 | 1.56732 / 42.8 | element 8 |
| 17 | 55.8105 | 1.5867 | air |  |
| 18 | 69.2849 | 7.121 | 1.497 / 81.6 | element 9 |
| 19 | -190.1472 | d19 | air |  |
| 20 | infinity | 2.7461 | air | stop in the patent, stop |
| 21 | -66.5271 | 2 | 1.48749 / 70.2 | element 10 |
| 22 | 98.0538 | 2.8326 | air |  |
| 23 | 235.9159 | 3.5305 | 1.5927 / 35.4 | element 11 |
| 24 | -147.2914 | 12.0497 | air |  |
| 25 | infinity | 28.9314 | air |  |
| 26 | 1909.9752 | 5.8059 | 1.5927 / 35.4 | element 12 |
| 27 | -90.9241 | 16.1331 | air |  |
| 28 | 69.1594 | 9.9988 | 1.4586 / 90.2 | element 13 |
| 29 | -154.3226 | 0.8832 | air |  |
| 30 | -246.4103 | 2.2 | 1.83481 / 42.7 | element 14 |
| 31 | 63.0793 | 3.4342 | air |  |
| 32 | 133.4242 | 10.2324 | 1.437 / 95.1 | element 15 |
| 33 | -63.9307 | 0.9978 | air |  |
| 34 | -59.0237 | 2.2 | 1.738 / 32.3 | element 16 |
| 35 | -126.262 | 0.2 | air |  |
| 36 | 86.4055 | 10.9539 | 1.4586 / 90.2 | element 17 |
| 37 | -98.6313 | d37 | air |  |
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
| f_1 | focal length | position 1 | 31.4887 | mm | 0.126 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.01078 | mm | 0.0157 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.6087 deg, position 1 | 17.35 | mm | 0.347 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 36.8333 | mm | 0.147 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01658 | mm | 0.0184 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 43.1684 | mm | 0.173 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99746 | mm | 0.0216 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated 0.766498), `bf_2` (calculated 0.682608), `bf_3` (calculated
  0.538949): object is at about 4000 mm, not infinity.
