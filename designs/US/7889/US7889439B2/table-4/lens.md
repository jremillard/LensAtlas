# Zoom lens, 13 elements, 30 to 107.09 mm, f/4.21 to 5.68

- lens: US7889439B2/table-4
- source: US7889439B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 107.09
- f_number: 4.21 to 5.68
- half_field_deg: 15.97 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with zoom lens
system, and method of manufacturing zoom lens system". It has 13 elements with spherical surfaces
only. The focal length is 30 to 107.09 mm at f/4.21 to 5.68, with a half field of 15.97 to 4.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 30 | 4.21 | 15.97 | 2.8 | 17.4541 | 15.7213 | 0.484692 |
| 2 | 71.4999 | 5.04 | 6.54 | 21.7359 | 7.0722 | 22.5407 | 0.482277 |
| 3 | 107.09 | 5.68 | 4.4 | 26.5682 | 1.5 | 27.9069 | 0.480365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.045 | 0.95 | 1.834 / 37.16 | element 1 |
| 2 | 57.2707 | 3 | 1.49782 / 82.52 | element 2 |
| 3 | -78.081 | 4.96 | air |  |
| 4 | 45.8457 | 3.39 | 1.49782 / 82.52 | element 3 |
| 5 | 2463.4485 | d5 | air |  |
| 6 | -51.4985 | 1.78 | 1.84666 / 23.78 | element 4 |
| 7 | -17.8534 | 0.8 | 1.56384 / 60.66 | element 5 |
| 8 | 28.7811 | 1.5 | air |  |
| 9 | -16.9251 | 0.8 | 1.62041 / 60.29 | element 6 |
| 10 | -301.4407 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | -401.0383 | 1.66 | 1.497 / 81.54 | element 7 |
| 13 | -35.3632 | 0.1 | air |  |
| 14 | 25.0498 | 3.08 | 1.603 / 65.44 | element 8 |
| 15 | -15.7224 | 0.8 | 1.80384 / 33.89 | element 9 |
| 16 | 203.8341 | 0.33 | air |  |
| 17 | 17.4417 | 2.36 | 1.618 / 63.33 | element 10 |
| 18 | -126.1678 | 9.45 | air |  |
| 19 | -130.2123 | 0.8 | 1.83481 / 42.71 | element 11 |
| 20 | 8.3229 | 3.1 | 1.62004 / 36.26 | element 12 |
| 21 | -21.328 | 2.5 | air |  |
| 22 | -10.0516 | 1.2 | 1.788 / 47.37 | element 13 |
| 23 | -17.1063 | d23 | air |  |
| 24 | infinity | 1 | 1.5168 / 64.12 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4999 | mm | 0.015 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.97 deg, position 1 | 8.5 | mm | 0.17 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 71.4999 | mm | 0.286 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5001 | mm | 0.0357 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.54 deg, position 2 | 8.5 | mm | 0.17 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 107.09 | mm | 0.428 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5002 | mm | 0.0535 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.4 deg, position 3 | 8.5 | mm | 0.17 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `bf_1` (calculated 0.484692): printed Bf 0.4999 against paraxial 0.485 from the
  printed radii and spaces (all three positions about 0.015-0.02 short).
