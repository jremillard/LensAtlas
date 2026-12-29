# Zoom lens, 23 elements, 71.8 to 194.5 mm, f/2.9

- lens: US8867144B2/embodiment-2
- source: US8867144B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 194.5
- f_number: 2.9
- half_field_deg: 17 to 6.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Inner focusing telephotographing zoom lens". It has
23 elements with spherical surfaces only. The focal length is 71.8 to 194.5 mm at f/2.9, with a half
field of 17 to 6.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 21 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d10 | d15 | d20 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.8 | 2.9 | 16.995 | 4.2635 | 18.2735 | 25.3011 | 15.6989 | 52.278058 |
| 2 | 135 | 2.9 | 8.96 | 31.2149 | 14.4022 | 12.8457 | 5.0743 | 52.27723 |
| 3 | 194.5 | 2.9 | 6.19 | 40.2635 | 20.2735 | 1.5 | 1.5 | 52.276274 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.0695 | 2 | 1.8061 / 33.27 | element 1 |
| 2 | 86.389 | 7.1516 | 1.437 / 95.1 | element 2 |
| 3 | 335.2996 | 0.2 | air |  |
| 4 | 108.3062 | 8.6332 | 1.497 / 81.61 | element 3 |
| 5 | -440.8938 | 0.2 | air |  |
| 6 | 87.358 | 5.8682 | 1.497 / 81.61 | element 4 |
| 7 | 258.769 | d7 | air |  |
| 8 | -436.3849 | 4.893 | 1.90366 / 31.31 | element 5 |
| 9 | -83.922 | 1.5 | 1.6968 / 55.46 | element 6 |
| 10 | 56.0461 | d10 | air |  |
| 11 | 373.3183 | 1.5 | 1.618 / 63.39 | element 7 |
| 12 | 36.5197 | 4.5 | 1.80518 / 25.46 | element 8 |
| 13 | 80.4129 | 3.8423 | air |  |
| 14 | -66.4998 | 1.5 | 1.72916 / 54.67 | element 9 |
| 15 | 255.9223 | d15 | air |  |
| 16 | 181.0687 | 4.5 | 1.65844 / 50.85 | element 10 |
| 17 | -144.4009 | 0.2 | air |  |
| 18 | 62.387 | 7.7276 | 1.48749 / 70.44 | element 11 |
| 19 | -46.0414 | 1.3 | 1.83481 / 42.72 | element 12 |
| 20 | -352.3157 | d20 | air |  |
| 21 | infinity | 11.6606 | air | stop |
| 22 | 47.6896 | 6.6162 | 1.7291 / 54.67 | element 13 |
| 23 | -209.7151 | 0.2 | air |  |
| 24 | 33.3934 | 3.4765 | 1.48749 / 70.44 | element 14 |
| 25 | 54.2887 | 1.9564 | air |  |
| 26 | 310.5595 | 1.5 | 1.8061 / 33.27 | element 15 |
| 27 | 23.124 | 7.2903 | 1.497 / 81.61 | element 16 |
| 28 | -371.5104 | 1.7 | air |  |
| 29 | 71.6469 | 3.8 | 1.76182 / 26.61 | element 17 |
| 30 | -79.4991 | 1 | 1.54072 / 47.2 | element 18 |
| 31 | 37.4048 | 3.3284 | air |  |
| 32 | -81.8037 | 1 | 1.60342 / 38.01 | element 19 |
| 33 | 35.4101 | 3 | air |  |
| 34 | 68.1495 | 3.1002 | 1.72916 / 54.67 | element 20 |
| 35 | -828.2488 | 0.2 | air |  |
| 36 | 210.7522 | 3.4497 | 1.497 / 81.61 | element 21 |
| 37 | -71.1434 | 2.2774 | air |  |
| 38 | -29.4822 | 1.3 | 1.91082 / 35.25 | element 22 |
| 39 | -102.8778 | 0.2 | air |  |
| 40 | 232.6053 | 4.0351 | 1.84666 / 23.78 | element 23 |
| 41 | -69.2522 | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.2642 | mm | 0.209 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.2642 | mm | 0.209 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 194.5 | mm | 0.778 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.2642 | mm | 0.209 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Field: the plots of the patent are labelled up to these angles.
