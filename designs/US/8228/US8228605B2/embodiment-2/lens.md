# Zoom lens, 17 elements, 71.75 to 292 mm, f/4.1 to 5.85

- lens: US8228605B2/embodiment-2
- source: US8228605B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.75 to 292
- f_number: 4.1 to 5.85
- half_field_deg: 16.84 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Anti-vibration zoom lens optics". It has 17
elements with spherical surfaces only. The focal length is 71.75 to 292 mm at f/4.1 to 5.85, with a
half field of 16.84 to 4.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 71.75 | 4.1 | 16.835 | 3.5 | 31.2341 | 4.3009 | 47.536995 |
| 2 | 150 | 4.83 | 8.205 | 32.0254 | 17.5696 | 2 | 62.698804 |
| 3 | 292 | 5.85 | 4.23 | 46.4397 | 2.5 | 6.0952 | 81.583349 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 343.8744 | 3.8144 | 1.48749 / 70.2 | element 1 |
| 2 | -343.8744 | 14.8434 | air |  |
| 3 | 65.4212 | 1.5 | 1.69895 / 30.1 | element 2 |
| 4 | 46.5711 | 8.4101 | 1.43875 / 94.9 | element 3 |
| 5 | -648.0663 | d5 | air |  |
| 6 | -213.5045 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 56.253 | 3.0571 | air |  |
| 8 | -55.1425 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 47.9635 | 4.1563 | 1.84666 / 23.8 | element 6 |
| 10 | -133.8489 | 1.3243 | air |  |
| 11 | -49.3822 | 1.2 | 1.618 / 63.4 | element 7 |
| 12 | -169.9332 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 79.138 | 4.3069 | 1.883 / 40.8 | element 8 |
| 15 | -79.138 | 0.2 | air |  |
| 16 | 56.1087 | 5.8909 | 1.497 / 81.5 | element 9 |
| 17 | -45.5752 | 1.2 | 1.90366 / 31.3 | element 10 |
| 18 | 156.9544 | d18 | air |  |
| 19 | 49.6914 | 5.071 | 1.48749 / 70.2 | element 11 |
| 20 | -64.2211 | 1 | 1.91082 / 35.3 | element 12 |
| 21 | 64.2211 | 0.2 | air |  |
| 22 | 34.7404 | 5.9458 | 1.51742 / 52.2 | element 13 |
| 23 | -82.3989 | 14.1294 | air |  |
| 24 | 1471.7974 | 3 | 1.8061 / 33.3 | element 14 |
| 25 | -27.2433 | 1 | 1.7725 / 49.6 | element 15 |
| 26 | 42.4849 | 3.5054 | air |  |
| 27 | 65.984 | 3.1265 | 1.8061 / 40.7 | element 16 |
| 28 | -134.3988 | 9.0657 | air |  |
| 29 | -20.1696 | 1.2 | 1.7725 / 49.6 | element 17 |
| 30 | -33.3862 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.75 | mm | 0.287 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.5369 | mm | 0.19 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.6975 | mm | 0.251 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 292 | mm | 1.17 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.5776 | mm | 0.326 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
