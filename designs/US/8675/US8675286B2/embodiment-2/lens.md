# Zoom lens, 18 elements, 103.003 to 290.988 mm, f/4.1 to 5.77

- lens: US8675286B2/embodiment-2
- source: US8675286B2
- example: Embodiment 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.003 to 290.988
- f_number: 4.1 to 5.77
- half_field_deg: 5.98 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 18 elements with spherical surfaces only. The focal length is
103.003 to 290.988 mm at f/4.1 to 5.77, with a half field of 5.98 to 2.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 | d22 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103.0032 | 4.1004 | 5.9794 | 4.2172 | 19.5937 | 14.1268 | 18.6868 | 20.950772 |
| 2 | 173.1303 | 5.20054 | 3.5002 | 49.3425 | 8.3597 | 10.8964 | 11.1025 | 20.936252 |
| 3 | 290.9878 | 5.77035 | 2.0995 | 64.6431 | 3.5293 | 11.5107 | 1.4924 | 45.280283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.1286 | 5 | 1.48749 / 70.4 | element 1 |
| 2 | -426.7603 | 0.2 | air |  |
| 3 | 80.1441 | 1.3353 | 1.64769 / 33.8 | element 2 |
| 4 | 45.7348 | 7 | 1.497 / 81.6 | element 3 |
| 5 | 278.2226 | d5 | air |  |
| 6 | 51.862 | 0.8638 | 1.69351 / 53.4 | element 4 |
| 7 | 36.7247 | 3.3874 | 1.5168 / 64.2 | element 5 |
| 8 | 99.9457 | d8 | air |  |
| 9 | -196.844 | 0.8 | 1.7552 / 27.5 | element 6 |
| 10 | 18.506 | 2.6412 | 1.94595 / 18 | element 7 |
| 11 | 74.9375 | 0.5043 | air |  |
| 12 | -410.341 | 0.8 | 1.90366 / 31.3 | element 8 |
| 13 | 46.0027 | d13 | air |  |
| 14 | infinity | 18.2132 | air | stop |
| 15 | 40.5576 | 2.6404 | 1.497 / 81.6 | element 9 |
| 16 | -143.7451 | 1.0597 | air |  |
| 17 | 212.1943 | 0.8 | 1.74 / 28.2 | element 10 |
| 18 | 29.2762 | 1.8517 | air |  |
| 19 | 57.9986 | 2.7167 | 1.5168 / 64.2 | element 11 |
| 20 | -57.287 | 0.2 | air |  |
| 21 | 24.0747 | 2.9449 | 1.52542 / 64.6 | element 12 |
| 22 | 403.4475 | d22 | air |  |
| 23 | 177.9198 | 0.8109 | 1.91082 / 35.2 | element 13 |
| 24 | 22.2405 | 1.735 | air |  |
| 25 | -53.5141 | 2.5777 | 1.80518 / 25.5 | element 14 |
| 26 | -13.2956 | 0.8 | 1.7433 / 49.2 | element 15 |
| 27 | 95.4847 | 1.4799 | air |  |
| 28 | 33.0354 | 3.936 | 1.48749 / 70.4 | element 16 |
| 29 | -22.2806 | 5.2895 | air |  |
| 30 | -18.6674 | 0.8 | 1.91082 / 35.2 | element 17 |
| 31 | -47.7642 | 0.2 | air |  |
| 32 | 123.8585 | 1.8491 | 1.84666 / 23.8 | element 18 |
| 33 | -110.386 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.0032 | mm | 0.412 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.95298 | mm | 0.0838 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 5.9794 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 173.1303 | mm | 0.693 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.93933 | mm | 0.0866 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.5002 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 290.9878 | mm | 1.16 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.287 | mm | 0.181 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0995 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
