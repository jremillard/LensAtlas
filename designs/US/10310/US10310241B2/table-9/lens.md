# Zoom lens, 14 elements, 56.497 to 290.4 mm, f/4.6 to 6.52

- lens: US10310241B2/table-9
- source: US10310241B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.497 to 290.4
- f_number: 4.6 to 6.52
- half_field_deg: 14.6 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 56.497 to 290.4 mm at f/4.6 to 6.52, with a half
field of 14.6 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 56.497 | 4.6 | 14.6 | 2.4 | 45.623 | 5.252 | 49.000752 |
| 2 | 105.725 | 4.96 | 7.6 | 46.685 | 23.956 | 9.966 | 49.723822 |
| 3 | 290.4 | 6.52 | 2.8 | 93.054 | 3 | 3.3 | 81.623355 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.233 | 5.94 | 1.56384 / 60.67 | element 1 |
| 2 | 2154.156 | 0.15 | air |  |
| 3 | 198.53 | 1.695 | 1.65412 / 39.68 | element 2 |
| 4 | 53.924 | 1.018 | air |  |
| 5 | 64.003 | 6.793 | 1.48749 / 70.24 | element 3 |
| 6 | 351.929 | d6 | air |  |
| 7 | -122.68 | 1.2 | 1.72 / 41.98 | element 4 |
| 8 | 23.598 | 3.29 | 1.84666 / 23.78 | element 5 |
| 9 | 145.444 | 2 | air |  |
| 10 | -85.911 | 1.1 | 1.834 / 37.16 | element 6 |
| 11 | 104.904 | d11 | air |  |
| 12 | 85.156 | 3.22 | 1.60311 / 60.64 | element 7 |
| 13 | -100.708 | 0.2 | air |  |
| 14 | 31.321 | 4.92 | 1.43875 / 94.94 | element 8 |
| 15 | -69.807 | 1.2 | 1.8061 / 33.27 | element 9 |
| 16 | 264.365 | 2.7 | air |  |
| 17 | infinity | 15.347 | air | stop |
| 18 | 63.407 | 1.1 | 1.8061 / 33.27 | element 10 |
| 19 | 28.316 | 1.524 | air |  |
| 20 | 196.667 | 4.54 | 1.58913 / 61.13 | element 11 |
| 21 | -70.259 | 0.2 | air |  |
| 22 | 27.416 | 3.73 | 1.58313 / 59.37 | element 12 |
| 23 | 149.019 | d23 | air |  |
| 24 | -1112.327 | 2.11 | 1.78472 / 25.68 | element 13 |
| 25 | -59.735 | 1.97 | air |  |
| 26 | -53.548 | 1 | 1.6968 / 55.53 | element 14 |
| 27 | 38.046 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.497 | mm | 0.226 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 49.997 | mm | 0.2 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.6 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 105.725 | mm | 0.423 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.721 | mm | 0.199 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.6 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 290.4 | mm | 1.16 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.617 | mm | 0.326 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 49.0008): VARIOUS DATA prints fB 49.997 at the wide end, but
  the table (d27=49.0008) gives 49.00; apparently a misprint of 48.997.
