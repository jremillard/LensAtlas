# Zoom lens, 22 elements, 40 to 120 mm, f/2.8

- lens: US11768348B2/example-15
- source: US11768348B2
- example: Numerical Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 120
- f_number: 2.8
- half_field_deg: 21.24 to 7.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
22 elements with spherical surfaces only. The focal length is 40 to 120 mm at f/2.8, with a half
field of 21.24 to 7.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d16 | d24 | d29 |
|---|---|---|---|---|---|---|
| 1 | 40 | 2.8 | 21.24 | 1.5 | 29.08 | 10 |
| 2 | 76 | 2.8 | 11.56 | 23.29 | 16.52 | 0.78 |
| 3 | 120 | 2.8 | 7.38 | 31.88 | 1.5 | 7.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -658.82797 | 2.5 | 1.696797 / 55.53 | element 1 |
| 2 | 64.49827 | 5.53338 | 1.761821 / 26.52 | element 2 |
| 3 | 114.88822 | 4.1127 | air |  |
| 4 | -529.58804 | 2.5 | 2.0033 / 28.27 | element 3 |
| 5 | 335.18776 | 2.5 | air |  |
| 6 | 155.28809 | 3 | 1.805181 / 25.42 | element 4 |
| 7 | 68.01964 | 9.69736 | 1.58913 / 61.14 | element 5 |
| 8 | -229.09667 | 13.83526 | air |  |
| 9 | 79.26444 | 2.85 | 1.75 / 35 | element 6 |
| 10 | 77.33014 | 1.57847 | air |  |
| 11 | 104.57459 | 9.04891 | 1.496999 / 81.54 | element 7 |
| 12 | -134.10375 | 0.19 | air |  |
| 13 | 100.62765 | 5.68359 | 1.496999 / 81.54 | element 8 |
| 14 | 1010.24105 | 0.19 | air |  |
| 15 | 60.11331 | 5.59697 | 1.48749 / 70.23 | element 9 |
| 16 | 133.60172 | d16 | air |  |
| 17 | 130.4137 | 1.425 | 1.772499 / 49.6 | element 10 |
| 18 | 25.43428 | 5.05115 | air |  |
| 19 | -80.71243 | 1.33 | 1.58913 / 61.14 | element 11 |
| 20 | 71.33862 | 1.14 | air |  |
| 21 | 39.71282 | 4.7946 | 1.84666 / 23.78 | element 12 |
| 22 | -492.15038 | 2.38984 | air |  |
| 23 | -44.09832 | 1.235 | 1.729157 / 54.68 | element 13 |
| 24 | 204.53054 | d24 | air |  |
| 25 | 160.20766 | 1.2 | 1.834 / 37.16 | element 14 |
| 26 | 59.69764 | 5.35002 | 1.496999 / 81.54 | element 15 |
| 27 | -81.72927 | 0.2 | air |  |
| 28 | 109.57425 | 3.45438 | 1.651597 / 58.55 | element 16 |
| 29 | -330.86043 | d29 | air |  |
| 30 | infinity | 2.78138 | air | stop |
| 31 | 26.64024 | 9.64842 | 1.58913 / 61.14 | element 17 |
| 32 | 1086.14206 | 10 | air |  |
| 33 | -52.54393 | 4.08354 | 1.90366 / 31.34 | element 18 |
| 34 | -21.55847 | 1.03762 | 1.738 / 32.26 | element 19 |
| 35 | 24.78539 | 4.43317 | air |  |
| 36 | 46.15269 | 6.62073 | 1.496999 / 81.54 | element 20 |
| 37 | -23 | 1.49239 | air |  |
| 38 | -18.34882 | 1.03762 | 1.772499 / 49.6 | element 21 |
| 39 | -45.28514 | 3.863 | air |  |
| 40 | 503.02067 | 7.91264 | 1.58913 / 61.14 | element 22 |
| 41 | -41.39046 | 43.92 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.92 | mm | 0.176 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 21.24 deg, position 1 | 15.55 | mm | 0.311 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 76 | mm | 0.304 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.92 | mm | 0.176 | printed | TABLE-US-00015 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.56 deg, position 2 | 15.55 | mm | 0.311 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 120 | mm | 0.48 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.92 | mm | 0.176 | printed | TABLE-US-00015 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.38 deg, position 3 | 15.55 | mm | 0.311 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.1759), `ih_2` (calculated 16.0329), `ih_3` (calculated
  16.1575): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 44.1155): printed BF 43.92 is the fixed last spacing;
  paraxial focus is 44.116.
- **Doubtful value** `bf_3` (calculated 44.3082): same, paraxial 44.308.
