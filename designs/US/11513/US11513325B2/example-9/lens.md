# Zoom lens, 19 elements, 87.424 to 165.267 mm, f/2.49 to 2.5

- lens: US11513325B2/example-9
- source: US11513325B2
- example: Numerical Example 9, TABLE-US-00035 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 87.424 to 165.267
- f_number: 2.49 to 2.5
- half_field_deg: 11.36 to 5.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 19 elements with spherical surfaces only. The focal
length is 87.424 to 165.267 mm at f/2.49 to 2.5, with a half field of 11.36 to 5.99 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 12000 from surface 1.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d8 | d18 | d39 | d45 |
|---|---|---|---|---|---|---|---|
| 1 | 87.4243 | 2.48662 | 11.3591 | 2 | 49.3474 | 16.5087 | 1.023234 |
| 2 | 120.1521 | 2.49963 | 8.2581 | 21.7998 | 23.4544 | 22.6019 | 1.014277 |
| 3 | 165.2674 | 2.50137 | 5.9941 | 42.6112 | 2 | 23.245 | 1.013552 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.6413 | 10.0175 | 1.497 / 81.6 | element 1 |
| 2 | -273.8412 | 0.2 | air |  |
| 3 | 311.4963 | 3.5326 | 1.72916 / 54.7 | element 2 |
| 4 | 892.256 | 3.3464 | air |  |
| 5 | -338.4911 | 3 | 1.5927 / 35.4 | element 3 |
| 6 | 89.9289 | 1.0408 | air |  |
| 7 | 93.7905 | 7.313 | 1.8042 / 46.5 | element 4 |
| 8 | 413.4332 | d8 | air |  |
| 9 | 132.0442 | 4.8128 | 1.738 / 32.3 | element 5 |
| 10 | 116030.5108 | 8.1492 | air |  |
| 11 | 261.4 | 2 | 1.5168 / 64.2 | element 6 |
| 12 | 74.5854 | 4.4387 | air |  |
| 13 | -155.9 | 2 | 1.5168 / 64.2 | element 7 |
| 14 | 52.1322 | 6.502 | air |  |
| 15 | -69.5287 | 2 | 1.5168 / 64.2 | element 8 |
| 16 | 280.9188 | 9.84 | air |  |
| 17 | 140.9568 | 3.5589 | 1.673 / 38.3 | element 9 |
| 18 | 2177.0494 | d18 | air |  |
| 19 | infinity | 17.7162 | air | stop in the patent, stop |
| 20 | 182.5469 | 6.9361 | 1.497 / 81.6 | element 10 |
| 21 | -95.2408 | 1.7296 | air |  |
| 22 | -70.1676 | 2.2 | 1.673 / 38.3 | element 11 |
| 23 | -145.58 | 3.7961 | air |  |
| 24 | 82.3858 | 7.5186 | 1.5927 / 35.4 | element 12 |
| 25 | -367.6821 | 6.9237 | air |  |
| 26 | -185.0059 | 2.2 | 1.673 / 38.3 | element 13 |
| 27 | 87.047 | 0.8957 | air |  |
| 28 | 98.3063 | 9.6956 | 1.4586 / 90.2 | element 14 |
| 29 | -85.4943 | 31.4417 | air |  |
| 30 | 57.9055 | 2.2 | 1.738 / 32.3 | element 15 |
| 31 | 52.404 | 12.7743 | air |  |
| 32 | -50.0388 | 2.2 | 1.58144 / 40.7 | element 16 |
| 33 | 156.3203 | 3.9223 | air |  |
| 34 | -562.0313 | 5.1125 | 1.738 / 32.3 | element 17 |
| 35 | -109.1371 | 0.2 | air |  |
| 36 | 165.5609 | 9.7787 | 1.4586 / 90.2 | element 18 |
| 37 | -92.3372 | 0.2 | air |  |
| 38 | 90.647 | 8.6852 | 1.4586 / 90.2 | element 19 |
| 39 | -479.2008 | d39 | air |  |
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
| f_1 | focal length | position 1 | 87.4243 | mm | 0.35 | printed | TABLE-US-00035 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02465 | mm | 0.0437 | printed | TABLE-US-00035 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 11.3591 deg, position 1 | 17.35 | mm | 0.347 | printed | TABLE-US-00035 or the text next to it |
| f_2 | focal length | position 2 | 120.1521 | mm | 0.481 | printed | TABLE-US-00035 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01614 | mm | 0.0601 | printed | TABLE-US-00035 or the text next to it |
| f_3 | focal length | position 3 | 165.2674 | mm | 0.661 | printed | TABLE-US-00035 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.01619 | mm | 0.0826 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated 0.392615), `bf_2` (calculated -0.174065), `bf_3`
  (calculated -1.22981): object is at about 12000 mm, not infinity.
