# Zoom lens, 8 elements, 14.399 to 40.319 mm, f/3.61 to 5.77

- lens: US8576493B2/embodiment-1
- source: US8576493B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.399 to 40.319
- f_number: 3.61 to 5.77
- half_field_deg: 40.07 to 15.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 8 elements and 5 aspheric surfaces. The focal length is 14.399
to 40.319 mm at f/3.61 to 5.77, with a half field of 40.07 to 15.12 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d16 |
|---|---|---|---|---|---|---|
| 1 | 14.3987 | 3.60517 | 40.071 | 6.5172 | 27.5753 | 29.099285 |
| 2 | 24.0939 | 4.7002 | 24.8202 | 7.1216 | 11.4836 | 39.82691 |
| 3 | 40.3185 | 5.76812 | 15.123 | 6.7444 | 2.1 | 57.557364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.7936 | 1.7 | 1.75039 / 45.5 | element 1 |
| 2 | 14.1196 | 7.2393 | air | asphere |
| 3 | 53.487 | 4.2089 | 1.63185 / 23.4 | element 2 |
| 4 | -64.3231 | d4 | air | asphere |
| 5 | -20.7467 | 1 | 1.5436 / 56 | element 3 |
| 6 | -70.8506 | d6 | air | asphere |
| 7 | infinity | 1.5 | air | stop |
| 8 | 17.1862 | 2.4704 | 1.6082 / 57.8 | element 4, asphere |
| 9 | 104.7887 | 0.2 | air | asphere |
| 10 | 26.6737 | 0.8 | 1.72342 / 38 | element 5 |
| 11 | 12.1625 | 4.9693 | 1.62041 / 60.3 | element 6 |
| 12 | -16.6209 | 0.2 | air |  |
| 13 | -242.0089 | 0.8184 | 1.70154 / 41.1 | element 7 |
| 14 | 11.9532 | 4.2926 | air |  |
| 15 | 41.5832 | 1.7643 | 1.5168 / 64.2 | element 8 |
| 16 | -346.6783 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.2869E-05 | -8.21557E-08 | -3.65299E-10 | -1.97419E-12 |
| 4 | 0 | -6.82611E-06 | -5.54081E-08 | 6.42339E-10 | -4.30705E-12 |
| 6 | 0 | -1.11598E-05 | 1.17977E-07 | -1.73302E-09 | 1.59732E-11 |
| 8 | 0 | -8.23363E-05 | -1.23544E-06 | -1.87392E-08 | -4.33067E-10 |
| 9 | 0 | 2.93472E-05 | -7.23152E-07 | -3.72748E-08 | -2.8725E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3987 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 29.09953 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.071 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.0939 | mm | 0.0964 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.82728 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.8202 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 40.3185 | mm | 0.161 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.55796 | mm | 0.23 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.123 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
