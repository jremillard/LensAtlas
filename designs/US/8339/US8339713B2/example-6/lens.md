# Zoom lens, 19 elements, 56.09 to 293.89 mm, f/4.56 to 5.88

- lens: US8339713B2/example-6
- source: US8339713B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.09 to 293.89
- f_number: 4.56 to 5.88
- half_field_deg: 14.9 to 2.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing zoom optical system". It has 19 elements with spherical surfaces only. The focal
length is 56.09 to 293.89 mm at f/4.56 to 5.88, with a half field of 14.9 to 2.79 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 56.09 | 4.56 | 14.9 | 3.83 | 40.36 | 4.2 | 7.03 | 6.91 | 40.599194 |
| 2 | 132 | 5.05 | 6.17 | 40.6 | 23.25 | 4.21 | 5.69 | 7.02 | 49.449221 |
| 3 | 293.89 | 5.88 | 2.79 | 53.09 | 2.4 | 7.8 | 4.85 | 5.45 | 72.674665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.7305 | 4.4 | 1.5168 / 64.1 | element 1 |
| 2 | -1290.528 | 0.2 | air |  |
| 3 | 85.1613 | 2 | 1.78472 / 25.68 | element 2 |
| 4 | 56.8668 | 8.2 | 1.497 / 81.54 | element 3 |
| 5 | -2366.3385 | d5 | air |  |
| 6 | -189.3057 | 1.2 | 1.741 / 52.67 | element 4 |
| 7 | 20.6513 | 4.02 | 1.84666 / 23.78 | element 5 |
| 8 | 52.5648 | 3.4 | air |  |
| 9 | -55.8119 | 1.2 | 1.804 / 46.57 | element 6 |
| 10 | 222.3881 | d10 | air |  |
| 11 | -104.2306 | 2.08 | 1.54339 / 65.18 | element 7 |
| 12 | -64.0241 | 0.2 | air |  |
| 13 | infinity | 0.2 | air | stop |
| 14 | 44.2255 | 3.63 | 1.6726 / 51.95 | element 8 |
| 15 | -369.7253 | 1 | 1.76182 / 26.56 | element 9 |
| 16 | -517.6143 | 0.2 | air |  |
| 17 | 67.4152 | 2.53 | 1.48749 / 70.41 | element 10 |
| 18 | 368.1426 | 0.2 | air |  |
| 19 | 41.1878 | 4.35 | 1.497 / 81.54 | element 11 |
| 20 | -65.7583 | 1.2 | 1.90366 / 31.27 | element 12 |
| 21 | 40.4588 | 0.2 | air |  |
| 22 | 34.4006 | 3.62 | 1.48749 / 70.41 | element 13 |
| 23 | -306.2846 | d23 | air |  |
| 24 | 169.9117 | 2.87 | 1.48749 / 70.41 | element 14 |
| 25 | -49.3144 | 0.2 | air |  |
| 26 | -58.5646 | 1 | 1.741 / 52.67 | element 15 |
| 27 | 23.8176 | 2.53 | 1.9503 / 29.37 | element 16 |
| 28 | 41.3244 | 7.88 | air |  |
| 29 | 27 | 5.49 | 1.795 / 45.29 | element 17 |
| 30 | 24.5831 | d30 | air |  |
| 31 | 50.7215 | 3.42 | 1.67687 / 31.64 | element 18 |
| 32 | -78.437 | d32 | air |  |
| 33 | -23.3861 | 1 | 1.801 / 34.96 | element 19 |
| 34 | -48.3317 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.09 | mm | 0.224 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.57 | mm | 0.162 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 14.9 deg, position 1 | 14.5 | mm | 0.29 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 132 | mm | 0.528 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.42 | mm | 0.198 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 293.89 | mm | 1.18 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.61 | mm | 0.29 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
